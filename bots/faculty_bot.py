
from data.faculty_data import faculty


def faculty_response(question):

    q = question.lower().strip()

    departments = sorted(set(
        teacher["department"] for teacher in faculty
    ))

    # Ask for department when user wants general faculty details
    if q in ["faculty", "faculty details", "teachers", "show faculty"]:
        return (
            "Please select a department to explore its faculty:\n\n"
            + "\n".join(f"- {department}" for department in departments)
        )

    # Search faculty by department
    selected_department = None

    for department in departments:
        if department.lower() in q:
            selected_department = department
            break

    if selected_department:

        teachers = [
            teacher for teacher in faculty
            if teacher["department"] == selected_department
        ]

        return (
            f"Faculty in {selected_department}:\n\n"
            + "\n\n".join(
                f"{i + 1}. {teacher['name']} - {teacher['designation']}"
                for i, teacher in enumerate(teachers)
            )
            + "\n\nAsk for a teacher's name to see their full profile."
        )

    # Search for a specific teacher
    for teacher in faculty:

        if teacher["name"].lower() in q:

            result = (
                f"Faculty Profile: {teacher['name']}\n"
                f"Department: {teacher['department']}\n"
                f"Designation: {teacher['designation']}\n"
                f"Qualification: {teacher['qualification']}\n"
                f"Experience: {teacher['experience']}\n"
                f"Specialisation: {teacher['specialisation']}\n"
                f"Subjects: {teacher['subjects']}\n"
                f"Office: {teacher['office']}\n"
                "Profile data: Fictional demonstration"
            )

            # Only show contact information when explicitly requested
            contact_words = [
                "contact", "email", "phone", "mobile", "number",
                "telephone", "reach"
            ]

            if any(word in q for word in contact_words):
                result += (
                    f"\nEmail: {teacher['email']}"
                    f"\nPhone: {teacher['phone']}"
                )
            else:
                result += "\nAsk for contact details if required."

            return result

    if any(word in q for word in ["department", "departments"]):
        return "Available departments:\n" + "\n".join(departments)

    return (
        "I am the Faculty Assistant.\n\n"
        "First, choose a department:\n"
        + "\n".join(f"- {department}" for department in departments)
        + "\n\nThen ask for a teacher's full profile."
    )
