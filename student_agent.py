# Student AI Agent - Pre-Assessment


def recommend_course(question: str) -> str:
    """Suggest courses based on common student interests."""
    normalized_question = question.lower()

    if any(word in normalized_question for word in ("artificial intelligence", "ai", "machine learning", "data science")):
        return ("Recommended course path: Python Programming → Data Structures → "
                "Statistics → Machine Learning → AI Fundamentals.")
    if any(word in normalized_question for word in ("web", "website", "frontend", "backend")):
        return ("Recommended course path: HTML & CSS → JavaScript → a frontend or "
                "backend framework → Databases → Web Development Project.")
    if any(word in normalized_question for word in ("cybersecurity", "security", "hacking")):
        return ("Recommended course path: Computer Networks → Linux → Information Security "
                "→ Cryptography → Ethical Hacking.")

    return ("Recommended course path: Start with Python, then choose Data Structures, "
            "Databases, and a subject-specific course based on your career interest.")


def suggest_study_timetable(question: str) -> str:
    """Provide a simple study timetable suggestion."""
    return (
        "Suggested study timetable:\n"
        "1. 8:00–9:00 AM: Revise yesterday's topics\n"
        "2. 9:00–11:00 AM: Deep study for one difficult subject\n"
        "3. 11:00–11:15 AM: Short break\n"
        "4. 11:15 AM–1:00 PM: Practice problems or projects\n"
        "5. 4:00–5:00 PM: Review and make summary notes\n"
        "6. 5:00–6:00 PM: Light revision or quiz practice"
    )


def get_response(question: str) -> str:
    """Return a response to a common college-related question."""
    normalized_question = question.lower().strip()

    if "library" in normalized_question:
        return "Please check the college library portal for the latest opening hours."
    if "admission" in normalized_question:
        return "Visit the admissions office or its official page for application requirements and deadlines."
    if "exam" in normalized_question:
        return "Exam schedules are usually available in the student portal or from the academic office."
    if "fee" in normalized_question or "payment" in normalized_question:
        return "You can find fee details and payment instructions in the student portal or accounts office."
    if "course" in normalized_question or "subject" in normalized_question:
        if any(word in normalized_question for word in ("recommend", "should take", "which course", "career path")):
            return recommend_course(normalized_question)
        return "Course information is available in the academic catalog or through your department."
    if any(word in normalized_question for word in ("timetable", "schedule", "study plan", "study routine")):
        return suggest_study_timetable(normalized_question)

    return "I do not have enough information to answer that yet. Please contact the relevant college office."


def main() -> None:
    print("College Student Agent")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("Student: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Agent: Goodbye!")
            break

        if not question:
            print("Agent: Please enter a question.")
            continue

        print(f"Agent: {get_response(question)}")


if __name__ == "__main__":
    main()
