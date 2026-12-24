import html
import json
import os
import re

import pandas as pd
import streamlit as st
from groq import Groq


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

MODEL_ID = "openai/gpt-oss-120b"

REQUIRED_COLUMNS = [
    "student_id",
    "name",
    "subject",
    "internal_marks",
    "external_marks",
    "attendance_pct",
]

st.set_page_config(
    page_title="Student Performance Insight Assistant",
    page_icon="📊",
    layout="wide",
)


# --------------------------------------------------
# PROFESSIONAL COLOUR THEME
# --------------------------------------------------

st.markdown(
    """
    <style>
    :root {
        --navy: #172554;
        --blue: #2563eb;
        --purple: #7c3aed;
        --teal: #0f9f9a;
        --ink: #172033;
        --muted: #64748b;
    }

    .stApp {
        background:
            radial-gradient(circle at 8% 4%, rgba(191, 219, 254, .55), transparent 28%),
            radial-gradient(circle at 95% 12%, rgba(221, 214, 254, .55), transparent 30%),
            linear-gradient(135deg, #f7faff 0%, #f5f3ff 48%, #f0fdfa 100%);
        color: var(--ink);
    }

    [data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0.72);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #172554 0%, #312e81 58%, #4338ca 100%);
    }
    [data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }
    [data-testid="stSidebar"] [data-testid="stAlert"] {
        background: rgba(255,255,255,.12);
        border: 1px solid rgba(255,255,255,.2);
    }

    .block-container {
        max-width: 1440px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    .hero-card {
        padding: 2.2rem 2.5rem;
        margin: .2rem 0 1rem 0;
        border-radius: 26px;
        color: white;
        background: linear-gradient(115deg, #172554 0%, #4338ca 58%, #7c3aed 100%);
        box-shadow: 0 18px 45px rgba(49, 46, 129, .20);
        position: relative;
        overflow: hidden;
    }
    .hero-card:after {
        content: "";
        position: absolute;
        width: 260px;
        height: 260px;
        right: -65px;
        top: -110px;
        border-radius: 50%;
        background: rgba(255,255,255,.10);
    }
    .hero-eyebrow {
        font-size: .76rem;
        letter-spacing: .16em;
        font-weight: 800;
        color: #c7d2fe;
        margin-bottom: .7rem;
    }
    .hero-card h1 {
        color: white !important;
        font-size: clamp(2rem, 4vw, 3.15rem);
        line-height: 1.08;
        font-weight: 800;
        margin: 0 0 .8rem 0;
    }
    .hero-card p {
        color: #e0e7ff;
        font-size: 1.05rem;
        max-width: 720px;
        margin-bottom: 1.1rem;
    }
    .hero-pill {
        display: inline-block;
        border: 1px solid rgba(255,255,255,.35);
        background: rgba(255,255,255,.13);
        border-radius: 999px;
        padding: .42rem .85rem;
        font-size: .83rem;
        font-weight: 650;
    }
    .trust-note {
        color: #334155;
        background: rgba(255,255,255,.82);
        border: 1px solid #dbeafe;
        border-left: 5px solid #0f9f9a;
        border-radius: 12px;
        padding: .85rem 1rem;
        margin: .7rem 0 1.5rem 0;
        font-size: .92rem;
    }

    h2, h3 {
        color: #1e2b55 !important;
        font-weight: 750 !important;
    }
    [data-testid="stMetric"] {
        background: linear-gradient(145deg, #ffffff 0%, #eef2ff 100%);
        border: 1px solid #dbeafe;
        border-radius: 18px;
        padding: 1rem 1.15rem;
        box-shadow: 0 8px 22px rgba(30, 64, 175, .07);
    }
    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-weight: 650;
    }
    [data-testid="stMetricValue"] {
        color: #312e81 !important;
        font-weight: 800;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(255,255,255,.88);
        border: 1px solid #e0e7ff;
        border-radius: 17px;
        box-shadow: 0 7px 20px rgba(30, 64, 175, .05);
    }
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid #dbeafe;
        border-radius: 14px;
        overflow: hidden;
    }

    .stButton > button, .stDownloadButton > button {
        border: 0;
        border-radius: 12px;
        color: white;
        font-weight: 700;
        background: linear-gradient(100deg, #2563eb 0%, #6d28d9 100%);
        box-shadow: 0 7px 18px rgba(79, 70, 229, .18);
        transition: transform .15s ease, box-shadow .15s ease;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        color: white;
        border: 0;
        transform: translateY(-2px);
        box-shadow: 0 10px 22px rgba(79, 70, 229, .27);
    }
    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,.78);
        border: 1px dashed #818cf8;
        border-radius: 16px;
        padding: .5rem;
    }
    [data-testid="stAlert"] {
        border-radius: 13px;
    }
    [data-baseweb="select"] > div {
        border-radius: 11px;
        border-color: #c7d2fe;
        background: rgba(255,255,255,.92);
    }
    .week-label {
        display: inline-block;
        color: #4338ca;
        background: #eef2ff;
        border-radius: 999px;
        padding: .28rem .7rem;
        font-size: .76rem;
        font-weight: 800;
        letter-spacing: .06em;
        margin-bottom: .55rem;
    }
    .week-subject {
        color: #172554;
        font-size: 1.08rem;
        font-weight: 800;
        margin-bottom: .55rem;
    }
    .week-task {
        color: #475569;
        font-size: .91rem;
        line-height: 1.5;
        padding: .42rem .55rem;
        margin: .25rem 0;
        background: #f8fafc;
        border-radius: 9px;
    }
    @media (max-width: 700px) {
        .hero-card { padding: 1.5rem; }
        .block-container { padding-left: 1rem; padding-right: 1rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-eyebrow">GENERATIVE AI • STUDENT ANALYTICS</div>
        <h1>📊 Student Performance<br>Insight Assistant</h1>
        <p>Turn classroom marks into meaningful insights and personalised
        four-week learning plans.</p>
        <div class="hero-pill">✦ Powered by Pandas + Groq AI</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="trust-note">🔒 All marks, totals, averages and filters are '
    'calculated using Pandas. Groq AI is used only to generate study plans.</div>',
    unsafe_allow_html=True,
)


# --------------------------------------------------
# 2. GET GROQ API KEY
# --------------------------------------------------

def get_api_key():
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    return key or os.getenv("GROQ_API_KEY", "")


# --------------------------------------------------
# 3. VALIDATE CSV DATASET
# --------------------------------------------------

def validate_dataframe(df):

    if df is None or df.empty:
        return False, "The uploaded CSV is empty."

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        return False, (
            "Missing required columns: "
            + ", ".join(missing)
        )

    if df[REQUIRED_COLUMNS].isnull().any().any():
        return False, (
            "The CSV contains missing values. "
            "Please correct the dataset and upload it again."
        )

    for col in ["student_id", "name", "subject"]:
        df[col] = df[col].astype(str).str.strip()

        if (df[col] == "").any():
            return False, f"Column '{col}' contains blank values."

    for col in [
        "internal_marks",
        "external_marks",
        "attendance_pct",
    ]:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce",
        )

        if df[col].isnull().any():
            return False, (
                f"Column '{col}' must contain numeric values only."
            )

    if not df["internal_marks"].between(0, 40).all():
        return False, "Internal marks must be between 0 and 40."

    if not df["external_marks"].between(0, 60).all():
        return False, "External marks must be between 0 and 60."

    if not df["attendance_pct"].between(0, 100).all():
        return False, "Attendance must be between 0 and 100."

    if df.duplicated(["student_id", "subject"]).any():
        return False, (
            "Duplicate student and subject records were found."
        )

    if (
        df.groupby("student_id")["name"].nunique() > 1
    ).any():
        return False, (
            "A student ID is associated with multiple names."
        )

    return True, "CSV validation successful."


# --------------------------------------------------
# 4. CALCULATE STUDENT PERFORMANCE USING PANDAS
# --------------------------------------------------

def prepare_data(raw_df):

    df = raw_df.copy()

    df["total_marks"] = (
        df["internal_marks"] + df["external_marks"]
    )

    df["total_out_of"] = 100

    subject_average = (
        df.groupby("subject", as_index=False)["total_marks"]
        .mean()
        .rename(
            columns={"total_marks": "class_average"}
        )
    )

    weakest = (
        df.sort_values(
            ["student_id", "total_marks", "subject"]
        )
        .groupby("student_id", as_index=False)
        .first()[
            ["student_id", "subject", "total_marks"]
        ]
        .rename(
            columns={
                "subject": "weakest_subject",
                "total_marks": "weakest_subject_marks",
            }
        )
    )

    return df, subject_average, weakest


# --------------------------------------------------
# 5. EXTRACT JSON FROM AI RESPONSE
# --------------------------------------------------

def extract_json(response_text):

    cleaned = response_text.strip()

    cleaned = re.sub(
        r"^```(?:json)?\s*",
        "",
        cleaned,
        flags=re.IGNORECASE,
    )

    cleaned = re.sub(
        r"\s*```$",
        "",
        cleaned,
    )

    start = cleaned.find("{")
    end = cleaned.rfind("}")

    if start == -1 or end == -1:
        raise ValueError(
            "The AI response does not contain valid JSON."
        )

    return json.loads(cleaned[start:end + 1])


# --------------------------------------------------
# 6. VALIDATE FOUR-WEEK STUDY PLAN
# --------------------------------------------------

def validate_plan(plan, subjects):

    if not isinstance(plan, dict):
        return False, "The AI response must be a JSON object."

    weeks = plan.get("study_plan")

    if not isinstance(weeks, list):
        return False, "Missing study_plan list."

    if len(weeks) != 4:
        return False, "The plan must contain exactly four weeks."

    allowed_subjects = set(subjects)

    for index, week in enumerate(weeks, start=1):

        if not isinstance(week, dict):
            return False, f"Week {index} is invalid."

        if week.get("week") != index:
            return False, "Week numbering must run from 1 to 4."

        focus = week.get("focus_subject")

        if not isinstance(focus, str):
            return False, f"Week {index} has an invalid subject."

        if focus not in allowed_subjects:
            return False, (
                f"Week {index} contains an unknown subject."
            )

        tasks = week.get("tasks")

        if (
            not isinstance(tasks, list)
            or not tasks
            or not all(
                isinstance(task, str) and task.strip()
                for task in tasks
            )
        ):
            return False, f"Week {index} needs valid study tasks."

        # Numerical claims in AI-generated tasks are not allowed.
        for task in tasks:
            if re.search(r"\d", task):
                return False, (
                    "Unsupported numerical content found in "
                    f"Week {index}. The AI must not invent marks, "
                    "averages or percentages."
                )

        # Avoid negative descriptions of students.
        combined_tasks = " ".join(tasks).lower()

        negative_terms = [
            "weak student",
            "poor student",
            "failure",
            "hopeless",
        ]

        if any(
            term in combined_tasks
            for term in negative_terms
        ):
            return False, (
                "The plan contains inappropriate negative language."
            )

    return True, "Study plan validation successful."


# --------------------------------------------------
# 7. GENERATE AI STUDY PLAN USING GROQ
# --------------------------------------------------

def generate_study_plan(
    student_name,
    student_rows,
    subject_average,
    weakest_subject,
):

    api_key = get_api_key()

    if not api_key:
        raise RuntimeError(
            "Groq API key not found. Add GROQ_API_KEY "
            "to Streamlit Secrets."
        )

    client = Groq(api_key=api_key)

    marks = student_rows[
        [
            "subject",
            "internal_marks",
            "external_marks",
            "total_marks",
            "attendance_pct",
        ]
    ].to_dict("records")

    computed_context = {
        "student_name": student_name,
        "student_marks": marks,
        "weakest_subject": weakest_subject,
        "class_average_by_subject": (
            subject_average.set_index("subject")[
                "class_average"
            ].round(2).to_dict()
        ),
    }

    subjects = student_rows["subject"].tolist()

    system_prompt = """
You are an encouraging academic study-planning assistant.

Create a personalised four-week study plan.

IMPORTANT RULES:

1. Use only the supplied computed data.
2. Focus first on the student's lowest-scoring subject.
3. Never invent marks, percentages or averages.
4. Do not calculate marks. Pandas has already calculated them.
5. Never describe a student negatively.
6. Use supportive and encouraging language.
7. Give practical study tasks.
8. Do not include numerical marks, percentages or
   unsupported numerical claims in task descriptions.
9. Use only the subjects supplied in the data.
10. Return valid JSON only.

Use exactly this JSON structure:

{
  "study_plan": [
    {
      "week": 1,
      "focus_subject": "Subject",
      "tasks": ["Task one", "Task two"]
    },
    {
      "week": 2,
      "focus_subject": "Subject",
      "tasks": ["Task one", "Task two"]
    },
    {
      "week": 3,
      "focus_subject": "Subject",
      "tasks": ["Task one", "Task two"]
    },
    {
      "week": 4,
      "focus_subject": "Subject",
      "tasks": ["Task one", "Task two"]
    }
  ]
}
"""

    user_prompt = (
        "Create a four-week study plan using this "
        "Pandas-computed student information:\n"
        + json.dumps(computed_context, ensure_ascii=False)
    )

    # Initial generation plus one retry if validation fails.
    for attempt in range(2):

        current_prompt = user_prompt

        if attempt == 1:
            current_prompt += (
                "\nYour previous response failed validation. "
                "Correct the response. Return valid JSON only. "
                "Do not include any numerical claims in tasks."
            )

        response = client.chat.completions.create(
            model=MODEL_ID,
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": current_prompt,
                },
            ],
        )

        content = response.choices[0].message.content or ""

        try:
            plan = extract_json(content)

            valid, message = validate_plan(
                plan,
                subjects,
            )

            if valid:
                return plan

            last_error = message

        except (ValueError, json.JSONDecodeError) as exc:
            last_error = str(exc)

    raise ValueError(
        "The AI response failed validation after one retry: "
        + last_error
    )


# --------------------------------------------------
# 8. SIDEBAR INFORMATION
# --------------------------------------------------

with st.sidebar:

    st.header("Application settings")

    st.write("AI provider: Groq")

    st.write(f"Model: `{MODEL_ID}`")

    st.info(
        "Your marks and averages are calculated using Pandas. "
        "Groq is used only for study-plan generation."
    )


# --------------------------------------------------
# 9. UPLOAD CSV FILE
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload student_marks.csv",
    type=["csv"],
)

if uploaded_file is None:

    st.info(
        "Upload the sample CSV from the project's data folder."
    )

    st.stop()


try:

    raw = pd.read_csv(uploaded_file)

except Exception as exc:

    st.error(f"Could not read the CSV file: {exc}")

    st.stop()


# --------------------------------------------------
# 10. VALIDATE AND PREPARE DATA
# --------------------------------------------------

valid, message = validate_dataframe(raw)

if not valid:

    st.error(message)

    st.stop()

st.success(message)

df, subject_average, weakest = prepare_data(raw)


# --------------------------------------------------
# 11. DISPLAY UPLOADED MARKS
# --------------------------------------------------

st.subheader("Uploaded student marks")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
)


# --------------------------------------------------
# 12. DISPLAY CLASS SUMMARY
# --------------------------------------------------

student_count = df["student_id"].nunique()

subject_count = df["subject"].nunique()

class_average = df["total_marks"].mean()

c1, c2, c3 = st.columns(3)

c1.metric("Total students", student_count)

c2.metric("Total subjects", subject_count)

c3.metric(
    "Class average",
    f"{class_average:.2f}/100",
)


# --------------------------------------------------
# 13. DISPLAY SUBJECT AVERAGE CHART
# --------------------------------------------------

left, right = st.columns(2)

with left:

    st.subheader("Class average by subject")

    st.bar_chart(
        subject_average.set_index("subject")[
            "class_average"
        ]
    )


# --------------------------------------------------
# 14. SELECT STUDENT
# --------------------------------------------------

with right:

    st.subheader("Student performance")

    student_options = (
        df[["student_id", "name"]]
        .drop_duplicates()
        .sort_values(["name", "student_id"])
    )

    student_ids = student_options["student_id"].tolist()

    selected_id = st.selectbox(
        "Select a student",
        student_ids,
        format_func=lambda sid: (
            f"{student_options.loc[
                student_options['student_id'] == sid, 'name'
            ].iloc[0]} ({sid})"
        ),
    )


selected_rows = df[
    df["student_id"] == selected_id
].copy()

selected_name = selected_rows["name"].iloc[0]


# --------------------------------------------------
# 15. STUDENT PERFORMANCE CHART
# --------------------------------------------------

with right:

    st.bar_chart(
        selected_rows.set_index("subject")[
            "total_marks"
        ]
    )


# --------------------------------------------------
# 16. COMPUTED PERFORMANCE EXPLANATION
# --------------------------------------------------

weakest_row = weakest[
    weakest["student_id"] == selected_id
].iloc[0]

weak_subject = weakest_row["weakest_subject"]

weak_marks = float(
    weakest_row["weakest_subject_marks"]
)

subject_class_average = float(
    subject_average.loc[
        subject_average["subject"] == weak_subject,
        "class_average",
    ].iloc[0]
)

difference = subject_class_average - weak_marks

st.subheader("Student performance insight")

st.info(
    f"Suggested focus area: {weak_subject}. "
    f"The student's score in this subject is "
    f"{weak_marks:.0f}/100, while the class average "
    f"for the same subject is "
    f"{subject_class_average:.2f}/100."
)

if difference > 0:

    st.write(
        f"The student's score is {difference:.2f} marks "
        "below the subject's class average. "
        "Additional practice in this subject may help "
        "improve performance."
    )

elif difference < 0:

    st.write(
        f"The student's score is {abs(difference):.2f} marks "
        "above the subject's class average. "
        "The student should continue practising to maintain "
        "this performance."
    )

else:

    st.write(
        "The student's score matches the class average "
        "in this subject."
    )


# --------------------------------------------------
# 17. GENERATE FOUR-WEEK AI STUDY PLAN
# --------------------------------------------------

st.subheader("Personalised four-week study plan")

if st.button(
    "Generate study plan with Groq AI",
    type="primary",
):

    try:

        with st.spinner(
            "Groq AI is preparing the study plan..."
        ):

            plan = generate_study_plan(
                selected_name,
                selected_rows,
                subject_average,
                weak_subject,
            )

        st.session_state["current_plan"] = plan

        st.session_state["current_student"] = selected_id

        st.success(
            "Your four-week study plan was generated "
            "and passed validation."
        )

    except Exception as exc:

        st.session_state.pop("current_plan", None)

        st.session_state.pop("current_student", None)

        st.error(
            f"Could not generate the study plan: {exc}"
        )

        st.warning(
            "Check your Groq API key, model access, "
            "internet connection and API availability."
        )


# --------------------------------------------------
# 18. DISPLAY AND DOWNLOAD STUDY PLAN
# --------------------------------------------------

if (
    st.session_state.get("current_student") == selected_id
    and st.session_state.get("current_plan")
):

    plan = st.session_state["current_plan"]

    st.success("Study plan is ready.")

    plan_df = pd.DataFrame(plan["study_plan"])

    plan_df["tasks"] = plan_df["tasks"].apply(
        lambda tasks: " • ".join(tasks)
    )

    st.markdown("### Your four-week learning roadmap")
    week_columns = st.columns(2)

    for index, week in enumerate(plan["study_plan"]):
        with week_columns[index % 2]:
            with st.container(border=True):
                # Escape dynamic values before inserting them into HTML.
                # This prevents model- or dataset-provided text from being
                # interpreted as HTML by the browser.
                safe_focus_subject = html.escape(str(week["focus_subject"]))
                st.markdown(
                    f'<div class="week-label">WEEK {week["week"]}</div>'
                    f'<div class="week-subject">📘 {safe_focus_subject}</div>',
                    unsafe_allow_html=True,
                )
                for task in week["tasks"]:
                    safe_task = html.escape(str(task))
                    st.markdown(
                        f'<div class="week-task">✓ {safe_task}</div>',
                        unsafe_allow_html=True,
                    )

    with st.expander("View study plan in table format"):
        st.dataframe(
            plan_df,
            use_container_width=True,
            hide_index=True,
        )

    # Download as CSV
    st.download_button(
        "Download study plan as CSV",
        data=plan_df.to_csv(
            index=False
        ).encode("utf-8"),
        file_name=(
            f"{selected_name.replace(' ', '_')}_study_plan.csv"
        ),
        mime="text/csv",
    )

    # Download as text
    text_content = "\n\n".join(
        (
            f"Week {week['week']} - "
            f"{week['focus_subject']}\n"
            + "\n".join(
                f"- {task}"
                for task in week["tasks"]
            )
        )
        for week in plan["study_plan"]
    )

    st.download_button(
        "Download study plan as text",
        data=text_content,
        file_name=(
            f"{selected_name.replace(' ', '_')}_study_plan.txt"
        ),
        mime="text/plain",
    )


# --------------------------------------------------
# 19. DISPLAY PANDAS SUBJECT AVERAGES
# --------------------------------------------------

with st.expander(
    "View subject averages calculated by Pandas"
):

    st.dataframe(
        subject_average,
        use_container_width=True,
        hide_index=True,
    )


# --------------------------------------------------
# 20. END OF APPLICATION
# --------------------------------------------------
