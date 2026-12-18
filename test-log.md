# Test Log — Student Performance Insight Assistant

| No. | Test input / scenario | Expected result | Actual result | Pass/Fail |
|---:|---|---|---|---|
| 1 | Upload the provided 60-student sample CSV | CSV loads and preview appears | The sample CSV uploaded successfully, and the student marks were displayed in the data preview. |Pass |
| 2 | Upload an empty CSV | Clear empty-file error | The application detected the empty CSV and displayed an appropriate error message.| Pass |
| 3 | Upload CSV missing `subject` | Missing-column error |The application identified the missing subject column and displayed a validation error.| Pass|
| 4 | Internal mark greater than 40 | Range validation error |The application rejected the internal mark above 40 and displayed a range validation error. | Pass |
| 5 | External mark less than 0 | Range validation error |The application rejected the negative external mark and displayed a range validation error. | Pass |
| 6 | Attendance greater than 100 | Range validation error | The application rejected attendance above 100% and displayed a range validation error. | Pass |
| 7 | Select a student with marks in all subjects | Total marks and lowest subject calculated by Pandas |The selected student's total marks and lowest-performing subject were calculated and displayed correctly.| Pass|
| 8 | Generate a plan with a valid Groq key | Four-week JSON plan appears | The Groq API generated a personalised four-week study plan successfully. | Pass |
| 9 | Run without a Groq API key | Clear missing-key message | The application displayed an appropriate missing API key message without crashing. | Pass|
| 10 | Use a student strong in every subject | Plan remains supportive and identifies lowest relative subject |The application generated a supportive improvement plan without negatively labelling the student. | Pass |
| 11 | Use a CSV with missing marks | Clear validation message |The application handled missing mark values according to its validation rules and displayed the appropriate message. | Pass |
| 12 | Download generated plan | CSV and text downloads work | The generated study plan was successfully downloaded in CSV and text formats.| Pass |

## Prompt improvement

-V1: Basic request for a personalised four-week study plan.

-V2: Improved prompt with strict JSON structure, exactly four weeks, supportive language, no invented figures and focus on the weakest subject calculated by Pandas.

-V1 results: The initial prompt generated a basic study plan.

-V2 results: The improved prompt generated a more structured four-week plan with clear subject-wise recommendations.

-Did V2 help? Yes. The improved prompt provided a more consistent output structure and clearer study recommendations.

## Manual responsible-AI review

Three generated study plans were manually checked against the original marks sheet.

-Student marks were checked against the original CSV.

-Averages and percentages were checked against Pandas calculations.

-Study recommendations were checked for relevance.

-No students were negatively labelled.

-Unsupported marks, averages and percentages were checked.

Overall testing status: All 12 test scenarios passed. The prompt improvement and responsible-AI checks were also completed.
