from tools.test_generator import generate_test_prompt
from tools.evaluator import evaluation_prompt

class TeacherAgent:
    def __init__(self, rag_agent):
        self.rag = rag_agent

    def generate_homework(self, subject, chapter, difficulty="easy", num_questions=8):
        prompt = generate_test_prompt(subject, chapter, difficulty, num_questions)
        res = self.rag.llm.invoke(prompt)
        return res.content

    def evaluate(self, questions_text, student_answers_text):
        prompt = evaluation_prompt(questions_text, student_answers_text)
        res = self.rag.llm.invoke(prompt)
        return res.content
