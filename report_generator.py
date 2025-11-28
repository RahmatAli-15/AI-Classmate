def parent_report_prompt(student_name, student_rows):
    """
    student_rows: list of dicts or pandas.DataFrame.to_dict(orient='records')
    """
    prompt = f"""
Create a short, parent-friendly progress report for student: {student_name}

Student data (last 3 months):
{student_rows}

Include:
- Attendance summary (percentage)
- Average score per subject
- Strengths and weaknesses
- Suggestions for next steps
Keep it concise and actionable.
"""
    return prompt
