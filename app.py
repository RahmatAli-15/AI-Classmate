import time
import re

from agents.rag_agent import RAGAgent
from agents.student_agent import StudentAgent
from agents.teacher_agent import TeacherAgent
from agents.parent_agent import ParentAgent


# -----------------------------------------------------------
# CLEAN TEXT FUNCTION (Only new addition)
# -----------------------------------------------------------
def clean_text(text):
    """Remove all unsupported Unicode so terminal does NOT show ✁ ☛ ☞ symbols."""
    if not isinstance(text, str):
        text = str(text)

    # Remove emojis, arrows, symbols, math unicode
    text = text.encode("ascii", "ignore").decode()

    # Replace multiple spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


# -----------------------------------------------------------
# TYPING PRINT
# -----------------------------------------------------------
def slow_print(text):
    """Typing-style print."""
    text = clean_text(text)   # CLEAN IT BEFORE PRINTING
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.02)
    print()


# -----------------------------------------------------------
# ROLE SELECTION
# -----------------------------------------------------------
def choose_role():
    slow_print("\n👋 Hello! Welcome to the AI School Assistant.")
    slow_print("I can help Students, Teachers, and Parents.\n")

    while True:
        role = input("👉 Who are you? (student / teacher / parent): ").strip().lower()
        if role in ["student", "teacher", "parent"]:
            return role
        slow_print("❌ Invalid choice. Please type: student / teacher / parent.\n")


# -----------------------------------------------------------
# STUDENT LOOP
# -----------------------------------------------------------
def student_loop(agent: StudentAgent):
    slow_print("\n🎓 Student Mode Activated!")
    slow_print("Ask any doubt from your textbooks.")
    slow_print("Type 'test' to generate a test, or 'exit' to quit.\n")

    while True:
        q = input("You: ").strip()

        if q.lower() == "exit":
            slow_print("Goodbye! 👋")
            break

        if q.lower() == "test":
            subject = input("Subject: ")
            chapter = input("Chapter: ")
            difficulty = input("Difficulty (easy/medium/hard): ") or "medium"
            slow_print("\n📝 Generating test...\n")

            test_text = agent.generate_test(subject, chapter, difficulty)
            print(clean_text(test_text))     # CLEAN OUTPUT
            print()
            continue

        # Ask doubt
        answer = agent.ask_doubt(q)
        print("\n🤖 Bot:", clean_text(answer), "\n")   # CLEAN OUTPUT


# -----------------------------------------------------------
# TEACHER LOOP
# -----------------------------------------------------------
def teacher_loop(agent: TeacherAgent):
    slow_print("\n👩‍🏫 Teacher Mode Activated!")
    slow_print("I can generate tests or evaluate answers.\n")

    while True:
        cmd = input("Enter 'generate', 'evaluate', or 'exit': ").strip().lower()

        if cmd == "exit":
            slow_print("Goodbye! 👋")
            break

        elif cmd == "generate":
            subject = input("Subject: ")
            chapter = input("Chapter: ")
            diff = input("Difficulty (easy/medium/hard): ") or "easy"

            slow_print("\n📝 Generating test/homework...\n")
            result = agent.generate_homework(subject, chapter, diff)
            print(clean_text(result))     # CLEAN OUTPUT
            print()

        elif cmd == "evaluate":
            slow_print("\nPaste questions:")
            questions = input("Questions: ")

            slow_print("Paste student answers:")
            answers = input("Answers: ")

            slow_print("\n📊 Evaluating...\n")
            evaluated = agent.evaluate(questions, answers)
            print(clean_text(evaluated))   # CLEAN OUTPUT
            print()

        else:
            slow_print("❌ Unknown command. Try again.\n")


# -----------------------------------------------------------
# PARENT LOOP
# -----------------------------------------------------------
def parent_loop(agent: ParentAgent):
    slow_print("\n👨‍👩‍👦 Parent Mode Activated!")
    slow_print("I can show your child's progress.\n")

    while True:
        name = input("Enter student name (or 'exit'): ").strip()

        if name.lower() == "exit":
            slow_print("Goodbye! 👋")
            break

        slow_print("\n📄 Generating report...\n")
        report = agent.view_progress(name)
        print(clean_text(report))   # CLEAN OUTPUT
        print()


# -----------------------------------------------------------
# MAIN
# -----------------------------------------------------------
def main():
    rag = RAGAgent(load_vectorstore=True)

    role = choose_role()

    if role == "student":
        agent = StudentAgent(rag)
        student_loop(agent)

    elif role == "teacher":
        agent = TeacherAgent(rag)
        teacher_loop(agent)

    elif role == "parent":
        agent = ParentAgent(rag)
        parent_loop(agent)


if __name__ == "__main__":
    main()
