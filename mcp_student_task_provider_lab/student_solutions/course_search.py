"""T1: case-insensitive course search."""

def search_courses(query: str, courses: list[dict]) -> list[dict]:
    if not isinstance(query, str):
        raise ValueError("Search query must be text.")
    query = query.strip().casefold()
    if not query:
        raise ValueError("Search query must not be empty.")
    matches = []
    for course in courses:
        if not isinstance(course, dict):
            raise ValueError("Every course record must be a dictionary.")
        code = str(course.get("code", ""))
        title = str(course.get("title", ""))
        if query in code.casefold() or query in title.casefold():
            matches.append(course)
    return matches
