"""
Custom exceptions for the employee management domain.
"""

class InvalidSalaryError(ValueError):
    """Raised when an invalid salary value is provided."""

class InvalidRaisePercentageError(ValueError):
    """Raised when an invalid raise percentage is provided."""
