import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import validate_dataframe, prepare_data, validate_plan


def valid_df():
    return pd.DataFrame({
        "student_id": ["S001", "S001"],
        "name": ["Student 1", "Student 1"],
        "subject": ["Math", "Physics"],
        "internal_marks": [30, 20],
        "external_marks": [45, 30],
        "attendance_pct": [90, 85],
    })


def test_valid_csv():
    ok, _ = validate_dataframe(valid_df())
    assert ok


def test_empty_csv():
    ok, _ = validate_dataframe(pd.DataFrame())
    assert not ok


def test_missing_column():
    df = valid_df().drop(columns=["subject"])
    ok, _ = validate_dataframe(df)
    assert not ok


def test_internal_marks_too_high():
    df = valid_df()
    df.loc[0, "internal_marks"] = 41
    ok, _ = validate_dataframe(df)
    assert not ok


def test_external_marks_too_low():
    df = valid_df()
    df.loc[0, "external_marks"] = -1
    ok, _ = validate_dataframe(df)
    assert not ok


def test_attendance_too_high():
    df = valid_df()
    df.loc[0, "attendance_pct"] = 101
    ok, _ = validate_dataframe(df)
    assert not ok


def test_non_numeric_marks():
    df = valid_df()
    df["internal_marks"] = df["internal_marks"].astype(object)
    df.loc[0, "internal_marks"] = "high"
    ok, _ = validate_dataframe(df)
    assert not ok


def test_prepare_data_calculates_totals():
    df, averages, weakest = prepare_data(valid_df())
    assert df.loc[0, "total_marks"] == 75
    assert set(averages.columns) == {"subject", "class_average"}
    assert weakest.iloc[0]["weakest_subject"] == "Physics"


def test_valid_four_week_plan():
    plan = {"study_plan": [
        {"week": i, "focus_subject": "Math", "tasks": ["Practice problems"]}
        for i in range(1, 5)
    ]}
    ok, _ = validate_plan(plan)
    assert ok


def test_plan_with_only_three_weeks_fails():
    plan = {"study_plan": [
        {"week": i, "focus_subject": "Math", "tasks": ["Practice"]}
        for i in range(1, 4)
    ]}
    ok, _ = validate_plan(plan)
    assert not ok
