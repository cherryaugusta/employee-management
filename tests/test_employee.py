import pytest
from employee_management.models import Employee, Developer, Manager
from employee_management.exceptions import InvalidRaisePercentageError, InvalidSalaryError

def test_employee_raise() -> None:
    emp = Employee("Bob", "E123", 50_000.0)
    assert emp.give_raise(10.0) == 55_000.0

def test_negative_salary_raises() -> None:
    with pytest.raises(InvalidSalaryError):
        Employee("Alice", "E124", -1.0)

def test_negative_raise_raises() -> None:
    emp = Employee("Bob", "E123", 50_000.0)
    with pytest.raises(InvalidRaisePercentageError):
        emp.give_raise(-5.0)

def test_developer_creation() -> None:
    dev = Developer("Charlie", "E125", 60_000.0, "Python")
    assert dev.primary_language == "Python"

def test_manager_creation() -> None:
    mgr = Manager("Dana", "E126", 70_000.0, team_size=5)
    assert mgr.team_size == 5

def test_manager_negative_team_size() -> None:
    with pytest.raises(ValueError):
        Manager("Eve", "E127", 80_000.0, team_size=-1)
