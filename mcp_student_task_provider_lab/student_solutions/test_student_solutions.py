import pytest
from student_solutions.course_search import search_courses
from student_solutions.prerequisite_checker import check_prerequisites
from student_solutions.credit_calculator import calculate_credit_hours

COURSES = [{"code":"CS301","title":"Data Structures"},{"code":"DS201","title":"Introduction to Data Science"},{"code":"AI301","title":"Artificial Intelligence"}]

def test_search_by_code_case_insensitive(): assert search_courses("cs301", COURSES) == [COURSES[0]]
def test_search_by_title(): assert search_courses("DATA SCIENCE", COURSES) == [COURSES[1]]
def test_search_no_match(): assert search_courses("biology", COURSES) == []
def test_search_empty_rejected():
    with pytest.raises(ValueError): search_courses("  ", COURSES)
def test_search_empty_course_list(): assert search_courses("data", []) == []
def test_prerequisites_satisfied(): assert check_prerequisites("CS401", ["CS301"], ["cs301"])["eligible"] is True
def test_prerequisites_missing(): assert check_prerequisites("CS401", ["CS301","MTH201"], ["CS301"])["missing_prerequisites"] == ["MTH201"]
def test_prerequisite_data_missing_is_unknown(): assert check_prerequisites("CS401", None, ["CS301"])["status"] == "unknown"
def test_credit_hours_total(): assert calculate_credit_hours([3, 4, 2])["total_credit_hours"] == 9
def test_credit_hours_zero_boundary(): assert calculate_credit_hours([0])["total_credit_hours"] == 0
def test_credit_hours_negative_rejected():
    with pytest.raises(ValueError): calculate_credit_hours([3, -1])
def test_credit_hours_non_numeric_rejected():
    with pytest.raises(ValueError): calculate_credit_hours([3, "three"])
def test_credit_hours_missing_rejected():
    with pytest.raises(ValueError): calculate_credit_hours([3, None])
def test_credit_hours_empty_rejected():
    with pytest.raises(ValueError): calculate_credit_hours([])
