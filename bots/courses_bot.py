
from data.courses_data import courses


def courses_response(question):

    q = question.lower().strip()

    # Find a particular course
    for course in courses:

        if course["name"].lower() in q:

            return (
                f"Course: {course['name']}\n"
                f"Level: {course['level']}\n"
                f"Duration: {course['duration']}\n"
                f"Department: {course['department']}\n\n"
                f"About the course:\n{course['about']}\n\n"
                f"Eligibility:\n{course['eligibility']}"
            )

    # List all courses
    if any(word in q for word in ["all courses", "list courses", "available courses"]):
        return "Demo course catalogue:\n\n" + "\n".join(
            f"{i + 1}. {course['name']} ({course['duration']})"
            for i, course in enumerate(courses)
        )

    # Search by department
    if "department" in q or "departments" in q:
        departments = sorted(set(
            course["department"] for course in courses
        ))

        return "Academic departments:\n" + "\n".join(departments)

    # Search by level
    if "postgraduate" in q or "master" in q:
        result = [
            c["name"] for c in courses
            if c["level"] == "Postgraduate"
        ]

        return "postgraduate courses:\n" + "\n".join(result)

    if "undergraduate" in q or "bachelor" in q:
        result = [
            c["name"] for c in courses
            if c["level"] == "Undergraduate"
        ]

        return "undergraduate courses:\n" + "\n".join(result)

    if "duration" in q or "years" in q:
        return "Ask about a particular course to see its duration."

    if "eligibility" in q or "qualification" in q:
        return "Tell me the name of a course to check its eligibility information."

    return (
        "I am the Courses Assistant.\n"
        "You can ask:\n"
        "- Show all courses\n"
        "- Tell me about MCA\n"
        "- BCA duration\n"
        "- MBA eligibility\n"
        "- Which department offers B.Tech Computer Science?"
    )
