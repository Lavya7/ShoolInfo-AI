
from data.campus_data import campus_data


def campus_response(question):

    q = question.lower().strip()

    # Academic blocks
    for name, details in campus_data["blocks"].items():
        if name.lower() in q:
            return (
                f"{name}\n"
                f"Location: {details['location']}\n"
                f"Departments: {', '.join(details['departments'])}\n"
                f"Facilities: {', '.join(details['facilities'])}\n"
                f"About: {details['description']}"
            )

    # Grounds
    for name, details in campus_data["grounds"].items():
        if name.lower() in q:
            return (
                f"{name}\n"
                f"Facilities: {', '.join(details['facilities'])}\n"
                f"About: {details['description']}"
            )

    # Cafes
    for name, details in campus_data["cafes"].items():
        if name.lower() in q:
            return (
                f"{name}\n"
                f"Location: {details['location']}\n"
                f"Available items: {', '.join(details['items'])}\n"
                f"About: {details['description']}"
            )

    # Gardens
    for name, details in campus_data["gardens"].items():
        if name.lower() in q:
            return (
                f"{name}\n"
                f"Features: {', '.join(details['features'])}\n"
                f"About: {details['description']}"
            )

    # Other facilities
    for name, description in campus_data["other_facilities"].items():
        if name.lower() in q:
            return f"{name}\n{description}"

    # General questions
    if any(word in q for word in ["block", "building", "academic block"]):
        return "academic buildings:\n" + "\n".join(
            campus_data["blocks"].keys()
        )

    if any(word in q for word in ["ground", "sports", "playground"]):
        return "sports facilities:\n" + "\n".join(
            campus_data["grounds"].keys()
        )

    if any(word in q for word in ["cafe", "cafeteria", "food", "canteen"]):
        return "food facilities:\n" + "\n".join(
            campus_data["cafes"].keys()
        )

    if any(word in q for word in ["garden", "park", "green"]):
        return "campus gardens:\n" + "\n".join(
            campus_data["gardens"].keys()
        )

    if "hostel" in q:
        return campus_data["other_facilities"]["Hostels"]

    if "library" in q:
        return campus_data["blocks"]["Library Block"]["description"]

    if "all facilities" in q or "campus facilities" in q:
        return (
            "Campus facilities in this demo:\n\n"
            "Academic blocks: " + ", ".join(campus_data["blocks"]) +
            "\nGrounds: " + ", ".join(campus_data["grounds"]) +
            "\nCafes: " + ", ".join(campus_data["cafes"]) +
            "\nGardens: " + ", ".join(campus_data["gardens"])
        )

    return (
        "I am the Campus Assistant. Ask me about academic blocks, "
        "buildings, sports grounds, cafes, gardens, hostels, library "
        "or other campus facilities."
    )
