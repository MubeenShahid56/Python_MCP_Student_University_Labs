"""Fictional academic catalogue and business logic for the MCP lab."""

COURSES = {
    "CS301": {
        "code": "CS301",
        "title": "Data Structures",
        "department": "Computer Science",
        "credit_hours": 3,
        "prerequisites": [],
        "capacity": 40,
        "enrolled": 32,
        "description": "Fundamental data structures and algorithmic techniques.",
    },
    "CS401": {
        "code": "CS401",
        "title": "Algorithms",
        "department": "Computer Science",
        "credit_hours": 3,
        "prerequisites": ["CS301"],
        "capacity": 35,
        "enrolled": 30,
        "description": "Algorithm design, analysis, and complexity.",
    },
    "DS201": {
        "code": "DS201",
        "title": "Introduction to Data Science",
        "department": "Data Science",
        "credit_hours": 3,
        "prerequisites": [],
        "capacity": 45,
        "enrolled": 41,
        "description": "Data science workflow, data preparation, and exploratory analysis.",
    },
    "AI301": {
        "code": "AI301",
        "title": "Introduction to Artificial Intelligence",
        "department": "Artificial Intelligence",
        "credit_hours": 3,
        "prerequisites": ["CS201"],
        "capacity": 35,
        "enrolled": 28,
        "description": "Search, knowledge representation, and introductory AI methods.",
    },
    "CS201": {
        "code": "CS201", "title": "Programming Fundamentals",
        "department": "Computer Science", "credit_hours": 3,
        "prerequisites": [], "capacity": 40, "enrolled": 25,
        "description": "Programming concepts and problem solving.",
    },
    "SE210": {
        "code": "SE210", "title": "Software Engineering",
        "department": "Software Engineering", "credit_hours": 3,
        "prerequisites": ["CS201"], "capacity": 30, "enrolled": 30,
        "description": "Software process, requirements, and design.",
    },
}

PROGRAMME_OUTLINE_BSDS = {
    "programme_code": "BSDS",
    "programme_name": "Bachelor of Science in Data Science (fictional sample)",
    "total_credit_hours": 130,
    "core_courses": ["CS201", "CS301", "DS201", "CS401"],
    "elective_courses": ["AI301", "SE210"],
    "notice": "Fictional classroom data; confirm all requirements with the official university system.",
}

MAX_TEACHING_CREDIT_HOURS = 18

REGISTRATION_POLICY = (
    "Registration teaching policy (fictional sample): students must satisfy all "
    "published course prerequisites and programme rules before registering. "
    "Course capacity and availability must be checked against the current official "
    "system. This sample catalogue is for classroom practice only and is not an "
    "authoritative university record. Any real registration change requires an "
    "authorized university workflow and appropriate confirmation."
)


def search_courses(query: str) -> list[dict]:
    """Search course codes, titles, departments, and descriptions."""
    query = query.strip().casefold()
    if not query:
        raise ValueError("Search query must not be empty.")

    matches = []
    for course in COURSES.values():
        searchable = " ".join(
            [course["code"], course["title"], course["department"], course["description"]]
        ).casefold()
        if query in searchable:
            matches.append(
                {
                    "code": course["code"],
                    "title": course["title"],
                    "department": course["department"],
                    "credit_hours": course["credit_hours"],
                }
            )
    return matches


def get_course(course_code: str) -> dict:
    """Return one course record or raise a clear error."""
    code = course_code.strip().upper()
    if code not in COURSES:
        raise ValueError(f"Unknown course code: {code}")
    return dict(COURSES[code])


def check_prerequisite(course_code: str, completed_courses: list[str]) -> dict:
    """Check whether all listed prerequisites are in the completed-course list."""
    course = get_course(course_code)
    if completed_courses is None:
        return {
            "course_code": course["code"], "eligible": False,
            "required_prerequisites": course["prerequisites"],
            "missing_prerequisites": [], "status": "unknown",
            "message": "Completed-course information is missing; eligibility cannot be confirmed.",
        }
    if not isinstance(completed_courses, list):
        raise ValueError("Completed courses must be supplied as a list.")
    completed = {code.strip().upper() for code in completed_courses if isinstance(code, str)}
    required = course["prerequisites"]
    missing = [code for code in required if code not in completed]

    if missing:
        return {
            "course_code": course["code"],
            "eligible": False,
            "required_prerequisites": required,
            "missing_prerequisites": missing,
            "message": "Prerequisite(s) not satisfied: " + ", ".join(missing),
        }

    return {
        "course_code": course["code"],
        "eligible": True,
        "required_prerequisites": required,
        "missing_prerequisites": [],
        "message": (
            f"Prerequisite satisfied: {', '.join(required)} is completed."
            if required
            else "No prerequisite is listed in the sample catalogue."
        ),
    }


def calculate_credit_hours(first_course_hours: int, second_course_hours: int) -> dict:
    """Calculate two course values, enforcing the sample 18-hour teaching limit."""
    values = (first_course_hours, second_course_hours)
    if any(type(value) is not int for value in values):
        raise ValueError("Credit hours must be whole-number integers.")
    if any(value < 0 for value in values):
        raise ValueError("Credit hours cannot be negative.")
    total = sum(values)
    if total > MAX_TEACHING_CREDIT_HOURS:
        raise ValueError(
            f"Total is {total} credit hours; the sample teaching limit is "
            f"{MAX_TEACHING_CREDIT_HOURS}. Reduce the selected load."
        )
    return {"total_credit_hours": total, "maximum_allowed": MAX_TEACHING_CREDIT_HOURS}


def get_course_capacity(course_code: str) -> dict:
    """Return fictional capacity information for a course."""
    course = get_course(course_code)
    return {
        "course_code": course["code"],
        "maximum_seats": course["capacity"],
        "enrolled_students": course["enrolled"],
        "remaining_seats": course["capacity"] - course["enrolled"],
    }
