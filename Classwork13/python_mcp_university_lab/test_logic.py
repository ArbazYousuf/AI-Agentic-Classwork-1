"""Small dependency-free test runner for the academic business logic."""

from academic_data import (
    calculate_credit_hours,
    check_prerequisite,
    search_courses,
)


def run_test(name, function):
    try:
        function()
        print(f"PASS: {name}")
    except Exception as exc:
        print(f"FAIL: {name} -> {exc}")
        raise


def test_search():
    results = search_courses("data")
    assert any(course["code"] == "DS201" for course in results)


def test_prerequisite_satisfied():
    result = check_prerequisite("CS401", ["CS301"])
    assert result["eligible"] is True


def test_prerequisite_not_satisfied():
    result = check_prerequisite("CS401", [])
    assert result["eligible"] is False
    assert result["missing_prerequisites"] == ["CS301"]


def test_credit_hours():
    result = calculate_credit_hours(4, 3)
    assert result["total_credit_hours"] == 7


if __name__ == "__main__":
    run_test("course search", test_search)
    run_test("prerequisite satisfied", test_prerequisite_satisfied)
    run_test("prerequisite not satisfied", test_prerequisite_not_satisfied)
    run_test("credit-hour calculation", test_credit_hours)
    print("All logic tests passed.")
