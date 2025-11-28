from tools.test_generator import generate_test_prompt

class StudentAgent:
    def __init__(self, rag_agent):
        self.rag = rag_agent

    def ask_doubt(self, question):
        return self.rag.answer(question, use_context=True)

    def generate_test(self, subject, chapter, difficulty="medium", num_questions=10):
        prompt = generate_test_prompt(subject, chapter, difficulty, num_questions)
        res = self.rag.llm.invoke(prompt)
        return res.content
