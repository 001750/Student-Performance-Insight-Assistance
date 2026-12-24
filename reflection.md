# Project Reflection

## Project Name
**AI-01: Student Performance Insight Assistant**

## 1. Introduction

This project gave me an opportunity to apply Generative AI concepts while developing a practical student performance analysis application. I worked with Python, Streamlit, Pandas, and Groq AI to build an application that processes student data and generates a structured study plan.

The project also helped me understand that developing an AI-powered application involves more than connecting an AI model. It requires suitable input data, clear prompts, output validation, code testing, and a user-friendly interface.

## 2. What I Learned

During this project, I developed and practised the following skills:

- **Python:** Improved my understanding of Python programming and application logic.
- **Pandas:** Learned to process student records, work with tabular data, and calculate performance information.
- **Streamlit:** Gained experience building an interactive web application.
- **Generative AI integration:** Learned how to connect an application to Groq AI and use it to generate study-plan content.
- **Prompt engineering:** Understood how adding context, clear instructions, and output requirements can improve AI responses.
- **GitHub:** Practised maintaining project files and documenting development work in a repository.
- **AI-assisted coding:** Used ChatGPT to review code, understand a potential issue, and develop a safer implementation.

## 3. Challenges Faced

Some of the areas that required attention during development included:

1. Preparing student data in a consistent format so that it could be processed correctly.
2. Handling missing, invalid, or incorrectly formatted values in the uploaded dataset.
3. Writing prompts that provide enough context for useful and relevant study-plan generation.
4. Requiring the AI response to follow a predictable structure that the application can validate.
5. Integrating the Groq AI response into the Streamlit interface.
6. Reviewing how AI-generated text is displayed safely in the application.

These challenges helped me understand the importance of checking both the input data and the AI-generated output.

## 4. How I Used Generative AI Tools

I used ChatGPT as a development assistant to help review code, explain programming concepts, improve prompts, and identify possible issues.

I used Groq AI in the application to generate a four-week study plan based on the processed student performance information.

I learned that AI tools can support development, but their suggestions and generated responses still need to be reviewed and tested. The developer remains responsible for checking the correctness and behaviour of the application.

## 5. Improvements Made Through Prompt Engineering

I prepared baseline and improved prompt versions to understand the effect of prompt quality.

The improved prompts included clearer context, more specific instructions, and defined output requirements. For the study-plan feature, the prompt was designed to request a four-week plan and use the processed student information rather than inventing marks or other details.

This activity helped me understand that a well-structured prompt can make AI responses more consistent and useful. Prompt evaluation should be performed using the same test data and clearly defined criteria.

## 6. AI-Assisted Coding and Debugging

During code review, I identified a potential unsafe HTML rendering risk in the display of AI-generated study-plan tasks. The original code inserted generated text directly into HTML.

I used the Python `html.escape()` function in the revised implementation to escape special HTML characters before displaying generated task text. This helps ensure that markup in the generated text is displayed as text instead of being interpreted as HTML.

I also prepared a small test to check the escaping behaviour. The full application still needs to be tested with a valid dataset and a working Groq API connection before its complete functionality can be confirmed.

## 7. What I Would Improve in the Future

If I continue developing this project, I would like to:

- Add more comprehensive validation for uploaded datasets.
- Test the application with different valid and invalid CSV files.
- Improve error messages for missing data and API connection problems.
- Evaluate prompt versions using the same datasets and record actual results.
- Add progress tracking so students can compare performance over time.
- Improve the study-plan recommendations based on verified student needs.
- Add more automated tests for data processing, output validation, and application behaviour.
- Review the application for security, reliability, and usability.

## 8. Overall Learning Experience

This project helped me connect programming, data analysis, and Generative AI in one practical application. I gained experience in developing a web interface, processing structured data, designing prompts, integrating an AI service, and reviewing code.

One of my main takeaways is that Generative AI is most useful when it is supported by clear instructions, reliable data, output validation, and proper testing. I also learned to treat AI-generated code as a suggestion that must be understood and checked before using it.

## 9. Conclusion

The Student Performance Insight Assistant was a valuable learning experience in applying Generative AI to an educational use case. It strengthened my practical understanding of Python, Pandas, Streamlit, prompt engineering, AI integration, and software testing.

The project has also encouraged me to continue improving my technical skills and to develop AI applications that are useful, reliable, and responsible.

---

**Student:** Harini Arunachalaraj  
**Course:** B.E. Aeronautical Engineering  
**Institution:** Sathyabama Institute of Science and Technology  
**Training:** Generative AI – T.I.M.E. Chennai

*Note: This reflection is a draft based on the project work documented so far. Before submission, review it and edit any statements that do not accurately describe your own experience or completed testing.*
