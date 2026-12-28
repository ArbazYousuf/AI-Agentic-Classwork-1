import pytest

from academic_data import (
    calculate_credit_hours,
    check_prerequisite,
    search_courses,
)


def test_search_finds_data_science():
    results = search_courses("data")
    assert any(row["code"] == "DS201" for row in results)


def test_search_rejects_empty_query():
    with pytest.raises(ValueError):
        search_courses("  ")


def test_prerequisite_satisfied():
    result = check_prerequisite("CS401", ["CS301"])
    assert result["eligible"] is True


def test_prerequisite_missing():
    result = check_prerequisite("CS401", [])
    assert result["eligible"] is False
    assert result["missing_prerequisites"] == ["CS301"]


def test_unknown_course():
    with pytest.raises(ValueError):
        check_prerequisite("CS999", [])


def test_credit_hours():
    assert calculate_credit_hours(4, 3)["total_credit_hours"] == 7


def test_negative_credit_hours_rejected():
    with pytest.raises(ValueError):
        calculate_credit_hours(-1, 3)


def test_non_integer_credit_hours_rejected():
    with pytest.raises(ValueError):
        calculate_credit_hours(3.5, 3)
