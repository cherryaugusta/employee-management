"""
Domain models for employees.

Implements core business logic with strict validation and type safety.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Final

from employee_management.exceptions import InvalidRaisePercentageError, InvalidSalaryError


@dataclass(slots=True)
class Employee:
    """
    Base employee model.

    Attributes
    ----------
    name : str
        Full name of the employee.
    employee_id : str
        Unique employee identifier.
    salary : float
        Annual salary in monetary units.
    """
    name: str
    employee_id: str
    salary: float

    MIN_SALARY: Final[float] = 0.0

    def __post_init__(self) -> None:
        if self.salary < self.MIN_SALARY:
            raise InvalidSalaryError("Salary must be non-negative.")

    def give_raise(self, percentage: float) -> float:
        """
        Increase the employee's salary by a percentage.

        Parameters
        ----------
        percentage : float
            Percentage increase (e.g., 10.0 for 10%).

        Returns
        -------
        float
            The updated salary.

        Raises
        ------
        InvalidRaisePercentageError
            If the percentage is negative.
        """
        if percentage < 0:
            raise InvalidRaisePercentageError("Raise percentage must be non-negative.")

        self.salary *= 1.0 + percentage / 100.0
        return self.salary


@dataclass(slots=True)
class Developer(Employee):
    """Developer employee with a primary programming language."""
    primary_language: str


@dataclass(slots=True)
class Manager(Employee):
    """Manager employee with a team size attribute."""
    team_size: int

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.team_size < 0:
            raise ValueError("Team size must be non-negative.")
