import pandas as pd
from tools.report_generator import parent_report_prompt
from config import STUDENT_DB_CSV

class ParentAgent:
    def __init__(self, rag_agent):
        self.rag = rag_agent
        # lazy load student DB
        self.df = None
        try:
            self.df = pd.read_csv(STUDENT_DB_CSV)
        except Exception:
            self.df = pd.DataFrame()

    def view_progress(self, student_name):
        if self.df.empty:
            raise FileNotFoundError("Student database not found or empty. Run generate_student_db.py first.")
        rows = self.df[self.df["name"].str.lower() == student_name.lower()]
        if rows.empty:
            return f"No data for {student_name}"
        rows_records = rows.to_dict(orient="records")
        prompt = parent_report_prompt(student_name, rows_records)
        res = self.rag.llm.invoke(prompt)
        return res.content
