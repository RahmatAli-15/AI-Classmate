def evaluation_prompt(questions_text, student_answers_text):
    prompt = f"""
You are an examiner. Evaluate the student answers provided.

QUESTIONS:
{questions_text}

STUDENT ANSWERS:
{student_answers_text}

Provide:
1) Score (out of 100)
2) Per-question marks
3) Corrected answers / model answers
4) Weak topics
Keep output structured and machine-readable.
"""
    return prompt
