import json
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from groq import Groq

REQUIRED_COLUMNS = [
    "student_id", "name", "subject",
    "internal_marks", "external_marks", "attendance_pct"
]
PRIORITY_NOTE = "All marks, totals, averages and filters are calculated by pandas, not by the AI."


def get_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""
    return key or os.getenv("GROQ_API_KEY", "")


def validate_dataframe(df):
    if df is None or df.empty:
        return False, "The uploaded CSV is empty."
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        return False, "Missing required columns: " + ", ".join(missing)
    if df[REQUIRED_COLUMNS].isnull().any().any():
        return False, "The CSV contains blank values in required columns. Please correct them and upload again."
    for col in ["internal_marks", "external_marks", "attendance_pct"]:
        converted = pd.to_numeric(df[col], errors="coerce")
        if converted.isnull().any():
            return False, f"Column '{col}' must contain numeric values only."
        df[col] = converted
    if not df["internal_marks"].between(0, 40).all():
        return False, "Internal marks must be between 0 and 40."
    if not df["external_marks"].between(0, 60).all():
        return False, "External marks must be between 0 and 60."
    if not df["attendance_pct"].between(0, 100).all():
        return False, "Attendance must be between 0 and 100."
    if (df["student_id"].astype(str).str.strip() == "").any():
        return False, "Student IDs cannot be blank."
    return True, "CSV validation successful."


def prepare_data(raw_df):
    df = raw_df.copy()
    df["total_marks"] = df["internal_marks"] + df["external_marks"]
    df["total_out_of"] = 100
    subject_average = (
        df.groupby("subject", as_index=False)["total_marks"]
        .mean()
        .rename(columns={"total_marks": "class_average"})
    )
    student_subject = df[["student_id", "name", "subject", "total_marks", "attendance_pct"]].copy()
    weakest = (
        student_subject.sort_values(["student_id", "total_marks", "subject"])
        .groupby("student_id", as_index=False)
        .first()[["student_id", "subject", "total_marks"]]
        .rename(columns={"subject": "weakest_subject", "total_marks": "weakest_subject_marks"})
    )
    return df, subject_average, weakest


def extract_json(text):
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start < 0 or end < start:
        raise ValueError("The AI response did not contain a JSON object.")
    return json.loads(cleaned[start:end + 1])


def validate_plan(plan):
    if not isinstance(plan, dict) or not isinstance(plan.get("study_plan"), list):
        return False, "The AI response must contain a 'study_plan' list."
    if len(plan["study_plan"]) != 4:
        return False, "The study plan must contain exactly four weeks."
    for index, week in enumerate(plan["study_plan"], start=1):
        if not isinstance(week, dict):
            return False, f"Week {index} must be a JSON object."
        if week.get("week") != index:
            return False, f"Week numbering must run from 1 to 4."
        if not isinstance(week.get("focus_subject"), str) or not week["focus_subject"].strip():
            return False, f"Week {index} needs a focus_subject."
        if not isinstance(week.get("tasks"), list) or not week["tasks"]:
            return False, f"Week {index} needs at least one task."
    return True, "Study plan structure is valid."


def generate_study_plan(student, student_rows, class_average, model):
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("Groq API key not found. Add GROQ_API_KEY to Streamlit Secrets or your .env file.")
    client = Groq(api_key=api_key)
    marks = student_rows[["subject", "internal_marks", "external_marks", "total_marks", "attendance_pct"]].to_dict("records")
    computed_context = {
        "student_name": str(student),
        "student_marks": marks,
        "class_average_by_subject": class_average.set_index("subject")["class_average"].round(2).to_dict()
    }
    system_prompt = (
        "You are an encouraging academic study-planning assistant. Use only the supplied computed data. "
        "Do not invent marks, averages, percentages, subjects, or attendance values. "
        "Never describe a student negatively or call them weak. Use supportive language. "
        "Return JSON only, with this exact structure: "
        '{"study_plan":[{"week":1,"focus_subject":"subject name","tasks":["task 1","task 2"]},'
        '{"week":2,"focus_subject":"subject name","tasks":["task 1"]},'
        '{"week":3,"focus_subject":"subject name","tasks":["task 1"]},'
        '{"week":4,"focus_subject":"subject name","tasks":["task 1"]}]} '
        "The study_plan must contain exactly four weeks. Do not include numerical marks, averages, or percentages in tasks. "
        "Make practical, age-appropriate study suggestions."
    )
    user_prompt = (
        "Create a personalised four-week study plan for this student using the following pandas-computed data. "
        "Focus first on the student's lowest-scoring subject. Return the required JSON only.\n"
        + json.dumps(computed_context, ensure_ascii=False)
    )
    response = client.chat.completions.create(
        model=model,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    content = response.choices[0].message.content or ""
    plan = extract_json(content)
    valid, message = validate_plan(plan)
    if not valid:
        raise ValueError(message)
    return plan


st.set_page_config(page_title="Student Performance Insight Assistant", page_icon="📊", layout="wide")
st.title("📊 Student Performance Insight Assistant")
st.write("Upload a class marks sheet, explore performance insights, and generate a personalised four-week study plan.")
st.caption(PRIORITY_NOTE)

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Groq model", value=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"))
    st.info("Add GROQ_API_KEY to Streamlit Community Cloud → App settings → Secrets. Never put the real key in GitHub.")

uploaded_file = st.file_uploader("Upload student_marks.csv", type=["csv"])
if uploaded_file is None:
    st.info("Upload the sample CSV from the project's data folder to begin.")
    sample_path = Path(__file__).parent / "data" / "student_marks.csv"
    if sample_path.exists():
        st.download_button("Download sample CSV", sample_path.read_bytes(), "student_marks.csv", "text/csv")
    st.stop()

try:
    raw = pd.read_csv(uploaded_file)
except Exception as exc:
    st.error(f"Could not read the CSV file: {exc}")
    st.stop()

valid, message = validate_dataframe(raw)
if not valid:
    st.error(message)
    st.stop()
st.success(message)

df, subject_average, weakest = prepare_data(raw)
st.subheader("Uploaded marks")
st.dataframe(df, use_container_width=True)

c1, c2, c3 = st.columns(3)
c1.metric("Students", df["student_id"].nunique())
c2.metric("Subjects", df["subject"].nunique())
c3.metric("Class average", f"{df['total_marks'].mean():.2f}/100")

left, right = st.columns(2)
with left:
    st.subheader("Class average by subject")
    st.bar_chart(subject_average.set_index("subject")["class_average"])
with right:
    st.subheader("Student performance")
    selected_student = st.selectbox("Select a student", sorted(df["name"].astype(str).unique()))
    selected_rows = df[df["name"].astype(str) == selected_student].copy()
    st.bar_chart(selected_rows.set_index("subject")["total_marks"])

student_id = selected_rows.iloc[0]["student_id"]
weakest_row = weakest[weakest["student_id"] == student_id]
if not weakest_row.empty:
    weak_subject = weakest_row.iloc[0]["weakest_subject"]
    weak_marks = weakest_row.iloc[0]["weakest_subject_marks"]
    st.info(f"Suggested focus area: **{weak_subject}**. This is the student's lowest total-mark subject ({weak_marks:.0f}/100).")

st.subheader("Personalised four-week study plan")
if st.button("Generate study plan with Groq AI", type="primary"):
    try:
        with st.spinner("Generating the study plan..."):
            plan = generate_study_plan(selected_student, selected_rows, subject_average, model)
        st.session_state["current_plan"] = plan
        st.session_state["current_student"] = selected_student
    except Exception as exc:
        st.error(f"Could not generate the study plan: {exc}")
        st.warning("Check your API key, internet connection, model availability, and the Groq API status.")

if st.session_state.get("current_student") == selected_student and st.session_state.get("current_plan"):
    plan = st.session_state["current_plan"]
    plan_df = pd.DataFrame(plan["study_plan"])
    plan_df["tasks"] = plan_df["tasks"].apply(lambda items: " • ".join(items))
    st.dataframe(plan_df, use_container_width=True, hide_index=True)
    st.download_button(
        "Download study plan as CSV",
        plan_df.to_csv(index=False).encode("utf-8"),
        f"{selected_student.replace(' ', '_')}_study_plan.csv",
        "text/csv",
    )
    st.download_button(
        "Download study plan as text",
        "\n".join(
            f"Week {row['week']} – {row['focus_subject']}\n" + "\n".join(f"- {task}" for task in row["tasks"])
            for row in plan["study_plan"]
        ),
        f"{selected_student.replace(' ', '_')}_study_plan.txt",
        "text/plain",
    )

with st.expander("View subject averages calculated by pandas"):
    st.dataframe(subject_average, use_container_width=True, hide_index=True)
