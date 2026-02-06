# Employee Management

## Project Overview

A production-ready Python project demonstrating clean architecture, strict typing, and professional repository standards through a simple employee management domain.

## Features

- Strongly typed domain models (Python 3.11+)
- Clean separation of domain logic and CLI interface
- Custom domain-specific exceptions
- Extensible inheritance model (Employee, Developer, Manager)
- CLI entry point for real-world usability
- Fully testable design

## Installation

```bash
git clone https://github.com/cherryaugusta/employee-management.git
cd employee-management
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## Usage

### Programmatic Usage

```python
from employee_management.models import Employee

emp = Employee("Bob", "E123", 50_000.0)
emp.give_raise(10.0)
print(emp.salary)
```

### Command-Line Interface

```bash
employee-cli --name Bob --id E123 --salary 50000 --raise-percent 10
```

## Project Structure

```
employee-management/
├── employee_management/           # Core package
│   ├── __init__.py
│   ├── models.py
│   ├── exceptions.py
│   └── cli.py
├── tests/
│   ├── __init__.py
│   └── test_employee.py
├── .gitignore
├── pyproject.toml
├── README.md
└── LICENSE
```

## Disclaimer

This project is intended for educational and professional portfolio demonstration purposes only.
