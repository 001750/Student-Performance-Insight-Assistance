# AI Coding Demonstration

## Project Name
**AI-01: Student Performance Insight Assistant**

## 1. Introduction

AI coding was used to review, improve, and debug the Student Performance Insight Assistant application. The application is developed using Python, Streamlit, Pandas, and Groq AI.

The purpose of this coding activity was to identify a potential issue in displaying AI-generated content and improve the safety and reliability of the application.

## 2. AI Tools and Technologies Used

- ChatGPT – AI-assisted code review and debugging.
- Visual Studio Code – Code editing and testing.
- Python – Application development.
- Streamlit – User interface.
- Pandas – Student data processing and analysis.
- Groq AI – AI-powered study-plan generation.

## 3. Problem Identification

During code review, a potential HTML injection risk was identified in the section that displays AI-generated study-plan tasks.

### Original Code (Before Improvement)

```python
for task in week["tasks"]:
    st.markdown(
        f'<div class="week-task">✓ {task}</div>',
        unsafe_allow_html=True,
    )
```

### Identified Issue

The AI-generated task was inserted directly into an HTML element without escaping special characters.

If generated content contained HTML markup, it could be interpreted as HTML rather than displayed as ordinary text. This created a potential HTML injection risk.

## 4. AI Prompt Used for Debugging

**Prompt given to ChatGPT:**

> Review my Python Streamlit application and identify potential issues in displaying AI-generated content. Explain the problem and provide a safe correction without changing the existing application functionality.

## 5. Corrected Code (After Improvement)

The Python `html` module was added to escape special HTML characters before displaying AI-generated content.

### Updated Import

```python
import html
```

### Updated Code

```python
for task in week["tasks"]:
    safe_task = html.escape(str(task))

    st.markdown(
        f'<div class="week-task">✓ {safe_task}</div>',
        unsafe_allow_html=True,
    )
```

The displayed subject name was also escaped before being inserted into HTML.

## 6. Explanation of the Improvement

The `html.escape()` function converts special HTML characters into safe HTML entities.

**Example input:**

```text
<b>Complete the assignment</b>
```

**Escaped output:**

```text
&lt;b&gt;Complete the assignment&lt;/b&gt;
```

This helps ensure that HTML markup in AI-generated text is displayed as text rather than interpreted as HTML.

## 7. Testing and Validation

The following checks should be performed to validate the improvement.

### Test 1: Python Syntax Check

Check the updated Python source for syntax errors.

### Test 2: HTML Escaping Test

Run this small test:

```python
import html

test_input = "<b>Complete the assignment</b>"
safe_output = html.escape(test_input)

assert safe_output == "&lt;b&gt;Complete the assignment&lt;/b&gt;"

print("HTML escaping test passed.")
```

**Expected output:**

```text
HTML escaping test passed.
```

### Test 3: Application Testing

1. Run the application using `streamlit run app.py`.
2. Upload a valid student dataset.
3. Check the student performance analysis.
4. Generate a study plan using Groq AI.
5. Confirm that the generated tasks are displayed correctly.

**Testing status:** Record the actual results after performing these checks. Do not mark the full application test as passed until it has been run successfully.

## 8. Benefits of AI-Assisted Coding

- Helped identify a potential security issue.
- Improved the handling of AI-generated content.
- Made HTML rendering safer.
- Improved understanding of Python debugging.
- Demonstrated how AI tools can support software development and code review.

## 9. Learning Outcomes

Through this activity, I learned how to use ChatGPT for code review, identify potential problems, apply Python-based corrections, and validate changes.

I also understood the importance of handling AI-generated content carefully when integrating AI services into web applications.

## 10. Conclusion

AI-assisted coding helped improve the safety of the Student Performance Insight Assistant by escaping AI-generated text before rendering it within HTML. This improvement is intended to preserve the application's existing functionality while reducing the risk of unsafe HTML rendering.

This activity helped me understand the practical use of Generative AI in software development, debugging, and application improvement.
