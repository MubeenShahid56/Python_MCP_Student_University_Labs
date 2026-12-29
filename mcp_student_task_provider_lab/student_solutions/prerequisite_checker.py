"""T2: prerequisite eligibility validation."""

def check_prerequisites(target_course: str, required_prerequisites: list[str] | None, completed_courses: list[str] | None) -> dict:
    if not isinstance(target_course, str) or not target_course.strip():
        raise ValueError("A target course code is required.")
    if required_prerequisites is None or completed_courses is None:
        return {"course_code": target_course.strip().upper(), "eligible": False, "missing_prerequisites": [], "status": "unknown", "message": "Required prerequisite or completion information is missing."}
    if not isinstance(required_prerequisites, list) or not isinstance(completed_courses, list):
        raise ValueError("Prerequisites and completed courses must be lists.")
    required = [str(x).strip().upper() for x in required_prerequisites]
    completed = {str(x).strip().upper() for x in completed_courses}
    if any(not x for x in required) or any(not x for x in completed):
        raise ValueError("Course codes must not be empty.")
    missing = [code for code in required if code not in completed]
    return {"course_code": target_course.strip().upper(), "eligible": not missing, "missing_prerequisites": missing, "status": "eligible" if not missing else "ineligible", "message": "All prerequisites are completed." if not missing else "Missing prerequisites: " + ", ".join(missing)}
