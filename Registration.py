"""
CCSU Campus Event Registration System
Core registration calculations and validation.

This module handles registration business rules independently
of the user interface.
"""

from dataclasses import dataclass
from decimal import Decimal

# REGISTRATION CONFIGURATION
BASE_FEES = {
    "s": Decimal("45.00"),
    "e": Decimal("70.00"),
    "g": Decimal("95.00")
}

PARTICIPANT_TYPES = {
    "s": "Student",
    "e": "Employee",
    "g": "Guest"
}

WORKSHOP_FEE = Decimal("30.00")
EVENING_PARKING_FEE = Decimal("12.00")

STUDENT_DISCOUNT = Decimal("0.20")
EMPLOYEE_DISCOUNT = Decimal("0.10")

ZERO = Decimal("0.00")

# REGISTRATION DATA MODEL
@dataclass
class Registration:
    participant_name: str
    participant_type: str
    registration_day: int
    workshop_selected: bool
    evening_selected: bool

    base_fee: Decimal
    discount: Decimal
    workshop_fee: Decimal
    parking_fee: Decimal
    total_fee: Decimal
    registration_category: str

# INPUT VALIDATION
def validate_name(name):
    """Validate and clean the participant name."""
    if not isinstance(name, str):
        raise ValueError("Participant name must be text.")
    name = name.strip()
    if not name:
        raise ValueError("Participant name cannot be empty.")
    return name


def validate_participant_type(participant_type):
    """Validate student, employee, or guest selection."""
    if not isinstance(participant_type, str):
        raise ValueError("Participant type must be text.")
    participant_type = participant_type.strip().lower()
    if participant_type not in PARTICIPANT_TYPES:
        raise ValueError("Participant type must be s, e, or g.")
    return participant_type


def validate_registration_day(day: int | str) -> int:
    """
    Validate that the registration day is a whole
    number between 1 and 7.
    """
    if isinstance(day, bool):
        raise ValueError("Registration day must be a whole number.")
    if isinstance(day, int):
        validated_day = day
    elif isinstance(day, str):
        day = day.strip()
        if not day.isdecimal():
            raise ValueError("Registration day must be a whole number.")
        validated_day = int(day)
    else:
        raise ValueError("Registration day must be a whole number.")
    if not 1 <= validated_day <= 7:
        raise ValueError("Registration day must be between 1 and 7.")
    return validated_day


def validate_yes_no(selection):
    """Convert a yes/no response into a Boolean value."""
    if not isinstance(selection, str):
        raise ValueError("Selection must be y or n.")
    selection = selection.strip().lower()
    if selection 
