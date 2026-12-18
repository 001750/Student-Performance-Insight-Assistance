# Test Log — Student Performance Insight Assistant

Run the app and complete at least 10 test inputs. Record the actual outcome; do not mark a test as passed unless you have run it.

| No. | Test input / scenario | Expected result | Actual result | Pass/Fail |
|---:|---|---|---|---|
| 1 | Upload the provided 60-student sample CSV | CSV loads and preview appears | Not tested | Pending |
| 2 | Upload an empty CSV | Clear empty-file error | Not tested | Pending |
| 3 | Upload CSV missing `subject` | Missing-column error | Not tested | Pending |
| 4 | Internal mark greater than 40 | Range validation error | Not tested | Pending |
| 5 | External mark less than 0 | Range validation error | Not tested | Pending |
| 6 | Attendance greater than 100 | Range validation error | Not tested | Pending |
| 7 | Select a student with marks in all subjects | Total marks and lowest subject calculated by Pandas | Not tested | Pending |
| 8 | Generate a plan with a valid Groq key | Four-week JSON plan appears | Not tested | Pending |
| 9 | Run without a Groq API key | Clear missing-key message | Not tested | Pending |
| 10 | Use a student strong in every subject | Plan remains supportive and identifies lowest relative subject | Not tested | Pending |
| 11 | Use a CSV with missing marks | Clear validation message | Not tested | Pending |
| 12 | Download generated plan | CSV and text downloads work | Not tested | Pending |

## Prompt improvement

- V1: Basic request for a four-week study plan.
- V2: Strict JSON structure, exactly four weeks, supportive language, no invented figures, and focus on computed weakest subject.
- V1 results: Fill after running.
- V2 results: Fill after running.
- Did V2 help? Explain using actual observations.

## Manual responsible-AI review

Check at least three generated plans against the source marks sheet. Confirm the plans do not label students negatively and do not invent marks, averages, or percentages.
