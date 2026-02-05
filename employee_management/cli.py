"""
Command-line interface for the employee management package.
"""

from __future__ import annotations
import argparse
from employee_management.models import Employee

def main() -> None:
    parser = argparse.ArgumentParser(description="Employee Management CLI")
    parser.add_argument("--name", required=True, help="Employee's full name")
    parser.add_argument("--id", required=True, help="Employee's unique ID")
    parser.add_argument("--salary", type=float, required=True, help="Employee's salary")
    parser.add_argument(
        "--raise-percent",
        type=float,
        default=0.0,
        help="Optional salary raise percentage",
    )

    args = parser.parse_args()

    employee = Employee(name=args.name, employee_id=args.id, salary=args.salary)

    if args.raise_percent > 0:
        new_salary = employee.give_raise(args.raise_percent)
        print(f"New salary for {employee.name}: {new_salary:.2f}")
    else:
        print(f"Employee {employee.name} created with salary {employee.salary:.2f}")


if __name__ == "__main__":
    main()
