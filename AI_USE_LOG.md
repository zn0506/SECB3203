# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 8
- Student name: WONG ZI NING
- Matric no: A24CS0313
- Group ID: n/a
- AI level: 1
- Tools cited: OpenAI (2026). ChatGPT (GPT-6.2). Retrieved 12–13 December 2026 from https://chat.openai.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [x] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 12 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: explain
- Prompt: Explain the concept and what to do in Lab 8, after that guide me task by task how to code it.
- Output: Explained gene count matrices, CPM normalisation, logarithmic transformation, Z-score standardisation, variance ranking, NumPy axes and broadcasting. Provided a task-by-task development plan.
- Verified by: Reading the Lab 8 student brief and reviewing the starter repository.
- My change: Followed the task sequence and used the explanations to understand the requirements before implementation.
- Used in: Lab 8 overall development.

## Entry 2

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: review
- Prompt: Review my Task 1. Where or which part should I improve?
- Output: Reviewed the CPM implementation and confirmed that the calculation, broadcasting and validation were correct. Explained that np.asarray() does not necessarily create a new array.
- Verified by: Running the visible CPM test and manually checking column totals, output data type, input preservation and zero-total validation.
- My change: Reviewed the explanatory comment concerning np.asarray() and retained the correct vectorised implementation.
- Used in: src/arrays.py — cpm().

## Entry 3

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: hint
- Prompt: Submitted Task 1 testing results and Git commit output to continue to Task 2.
- Output: Explained logarithmic transformation, pseudocounts, element-wise operations and input validation. Provided implementation hints and a partially completed code scaffold.
- Verified by: Comparing calculated logarithmic values with expected mathematical results and running pytest.
- My change: Completed the expressions for pseudocount validation, negative input validation and logarithmic transformation.
- Used in: src/arrays.py — log2p().

## Entry 4

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: review
- Prompt: Review my Task 2. Where or which part should I improve?
- Output: Reviewed the implementation and confirmed that the logarithmic transformation, input validation and output shape met the task requirements.
- Verified by: Running the visible test and manually testing default and custom pseudocounts, negative inputs, invalid pseudocounts and non-square matrices.
- My change: Retained the vectorised implementation and verified that invalid inputs raised ValueError.
- Used in: src/arrays.py — log2p().

## Entry 5

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: hint
- Prompt: Submitted Task 2 testing results and Git commit output to continue to Task 3.
- Output: Explained Z-score standardisation, population standard deviation, axis selection, keepdims=True, broadcasting and safe division. Provided a partially completed implementation scaffold.
- Verified by: Performing manual Z-score calculations and comparing the results with NumPy output.
- My change: Completed the expressions for row means, row standard deviations, mean centering and safe division.
- Used in: src/arrays.py — zscore_rows().

## Entry 6

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: review
- Prompt: Review my Task 3. Where or which part should I improve?
- Output: Reviewed the Z-score implementation and explained how np.divide(), out and where prevent division by zero and retain zero values for constant rows.
- Verified by: Running pytest and manually checking row means, standard deviations, output shape, zero-variance rows and RuntimeWarning handling.
- My change: Retained the implementation using population standard deviation and conditional NumPy division.
- Used in: src/arrays.py — zscore_rows().

## Entry 7

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: hint
- Prompt: Submitted Task 3 testing results and Git commit output to continue to Task 4.
- Output: Explained variance, np.argsort(), descending sorting, stable sorting and array slicing. Provided implementation hints and a partially completed code scaffold.
- Verified by: Manually calculating row variances and comparing the expected ranking with NumPy results.
- My change: Completed the expressions for row variance, stable descending sorting and selecting the top n indices.
- Used in: src/arrays.py — top_variable().

## Entry 8

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: review
- Prompt: Review my Task 4. Where or which part should I improve?
- Output: Reviewed the implementation and provided testing commands for descending ranking, equal variances, integer output and cases where n exceeds the number of rows.
- Verified by: Running the visible test and manually checking stable sorting, non-square matrices, oversized n and n equal to zero.
- My change: Retained the stable sorting implementation and verified its behaviour using different input matrices.
- Used in: src/arrays.py — top_variable().

## Entry 9

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: tests-plan
- Prompt: Submitted Task 4 testing, dataset analysis and Git commit results to continue to Task 5.
- Output: Explained pytest.approx(), automated assertions, non-square matrix testing and zero-variance testing. Provided example test inputs, expected values and partially completed test scaffolds.
- Verified by: Calculating expected Z-scores manually and comparing them with the implemented function.
- My change: Completed three test functions covering normal calculations, non-square matrices and zero-variance rows.
- Used in: tests/test_lab08_arrays.py.

## Entry 10

- Date: 13 December 2026
- Tool: OpenAI (2026). ChatGPT. Retrieved from https://chat.openai.com
- Purpose: review
- Prompt: Review my Task 5. Where or which part should I improve?
- Output: Reviewed the three test functions and explained how the assertions verify numerical accuracy, output shape, standard deviation and the absence of RuntimeWarning, NaN and infinity.
- Verified by: Running the three own tests and the complete pytest suite. All seven tests passed.
- My change: Retained the three tests, including warning detection and checks for invalid numerical values.
- Used in: tests/test_lab08_arrays.py.

