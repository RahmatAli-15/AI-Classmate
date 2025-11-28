def generate_test_prompt(subject, chapter, difficulty="medium", num_questions=10):
    """
    Return a prompt text for LLM-based test generation.
    Teacher or student agent can call LLM with this prompt.
    """
    prompt = f"""
Create a {difficulty} level test for Class 12 {subject}.
Chapter: {chapter}
Number of Questions: {num_questions}
Include:
- 40% MCQs
- 30% Short answer questions
- 30% Long/numerical problems (if applicable)
Provide answers and short marking scheme.
"""
    return prompt
