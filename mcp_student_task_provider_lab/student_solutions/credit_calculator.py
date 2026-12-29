"""T3: validated total credit-hour calculator."""

def calculate_credit_hours(course_hours: list) -> dict:
    if course_hours is None:
        raise ValueError("Credit-hour values are required; received None.")
    if not isinstance(course_hours, (list, tuple)):
        raise ValueError("Credit hours must be supplied as a list or tuple.")
    if not course_hours:
        raise ValueError("At least one course credit-hour value is required.")
    total = 0
    for index, value in enumerate(course_hours, start=1):
        if value is None:
            raise ValueError(f"Credit hours for course {index} are missing.")
        if type(value) not in (int, float):
            raise ValueError(f"Credit hours for course {index} must be numeric.")
        if value < 0:
            raise ValueError(f"Credit hours for course {index} cannot be negative.")
        total += value
    return {"total_credit_hours": total, "course_count": len(course_hours)}
