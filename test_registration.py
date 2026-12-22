"""
CCSU Campus Event Registration System
-------------------------------------
Automated unit tests.

Tests registration calculations, validation rules,
registration categories, and all 84 valid combinations.
"""

import unittest

from decimal import Decimal
from itertools import product

from registration import (
    create_registration,
    validate_name,
    validate_participant_type,
    validate_registration_day,
    validate_yes_no,
    calculate_base_fee,
    calculate_discount,
    calculate_workshop_fee,
    calculate_parking_fee,
    determine_registration_category
)


class TestRegistrationValidation(unittest.TestCase):
    """Test participant input validation."""

    def test_valid_name(self):
        self.assertEqual(validate_name("  Lisa Evans  "),"Lisa Evans")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            validate_name("")

    def test_whitespace_name(self):
        with self.assertRaises(ValueError):
            validate_name("   ")

    def test_invalid_name_type(self):
        with self.assertRaises(ValueError):
            validate_name(123)

    def test_valid_participant_types(self):
        for participant_type in ["s", "e", "g"]:
            with self.subTest(participant_type=participant_type):
                self.assertEqual(validate_participant_type(participant_type),participant_type)

    def test_uppercase_participant_type(self):
        self.assertEqual(validate_participant_type("S"),"s")

    def test_invalid_participant_type(self):
        for value in ["x", "", "student", "123"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_participant_type(value)

    def test_valid_registration_days(self):
        for day in range(1, 8):
            with self.subTest(day=day):
                self.assertEqual(validate_registration_day(str(day)),day)

    def test_invalid_registration_days(self):
        invalid_days = ["0","8","-1","abc","","2.5"]
        for day in invalid_days:
            with self.subTest(day=day):
                with self.assertRaises(ValueError):
                    validate_registration_day(day)

    def test_invalid_boolean_day(self):
        with self.assertRaises(ValueError):
            validate_registration_day(True)

    def test_yes_no_validation(self):
        self.assertTrue(validate_yes_no("y"))
        self.assertTrue(validate_yes_no("Y"))

        self.assertFalse(validate_yes_no("n"))
        self.assertFalse(validate_yes_no("N"))

    def test_invalid_yes_no(self):
        for value in ["maybe", "", "yes", "no", "1"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_yes_no(value)


class TestRegistrationCalculations(unittest.TestCase):
    """Test individual registration fee calculations."""

    def test_base_fees(self):
        expected_fees = {
            "s": Decimal("45.00"),
            "e": Decimal("70.00"),
            "g": Decimal("95.00")
        }

        for participant_type, expected in expected_fees.items():
            with self.subTest(participant_type=participant_type):
                self.assertEqual(calculate_base_fee(participant_type),expected)

    def test_student_early_discount(self):
        for day in [1, 2]:
            with self.subTest(day=day):
                self.assertEqual(calculate_discount("s",day,Decimal("45.00")),Decimal("9.00"))

    def test_student_discount_expires(self):
        self.assertEqual(
            calculate_discount("s",3,Decimal("45.00")),Decimal("0.00"))

    def test_employee_early_discount(self):
        for day in [1, 2, 3]:
            with self.subTest(day=day):
                self.assertEqual(calculate_discount("e",day,Decimal("70.00")),Decimal("7.00"))

    def test_employee_discount_expires(self):
        self.assertEqual(calculate_discount("e",4,Decimal("70.00")),Decimal("0.00"))

    def test_guest_no_discount(self):
        for day in range(1, 8):
            with self.subTest(day=day):
                self.assertEqual(calculate_discount("g",day,Decimal("95.00")),Decimal("0.00"))

    def test_workshop_fee(self):
        self.assertEqual(calculate_workshop_fee(True),Decimal("30.00"))
        self.assertEqual(calculate_workshop_fee(False),Decimal("0.00"))

    def test_parking_waiver(self):
        for participant_type in ["s", "e"]:
            with self.subTest(participant_type=participant_type):
                self.assertEqual(calculate_parking_fee(participant_type,True,True),Decimal("0.00"))

    def test_guest_parking_fee(self):
        self.assertEqual(calculate_parking_fee("g",True,True),Decimal("12.00"))

    def test_no_evening_session_no_parking(self):
        for participant_type in ["s", "e", "g"]:
            with self.subTest(participant_type=participant_type):
                self.assertEqual(calculate_parking_fee(participant_type,True,False),Decimal("0.00"))


class TestRegistrationCategories(unittest.TestCase):
    """Test registration category thresholds."""

    def test_budget_registration(self):
        for total in ["0.00", "36.00", "60.00"]:
            with self.subTest(total=total):
                self.assertEqual(determine_registration_category(Decimal(total)),"Budget Registration")

    def test_standard_registration(self):
        for total in ["60.01", "66.00", "100.00"]:
            with self.subTest(total=total):
                self.assertEqual(determine_registration_category(Decimal(total)),"Standard Registration")

    def test_premium_registration(self):
        for total in ["100.01", "125.00", "137.00"]:
            with self.subTest(total=total):
                self.assertEqual(determine_registration_category(Decimal(total)),"Premium Registration")

class TestCompleteRegistrations(unittest.TestCase):
    """Test complete registration processing."""

    def test_original_assignment_example(self):
        registration = create_registration("armouss","s",1,True,True)
        self.assertEqual(registration.base_fee,Decimal("45.00"))
        self.assertEqual(registration.discount,Decimal("9.00"))
        self.assertEqual(registration.workshop_fee,Decimal("30.00"))
        self.assertEqual(registration.parking_fee,Decimal("0.00"))
        self.assertEqual(registration.total_fee,Decimal("66.00"))
        self.assertEqual(registration.registration_category,"Standard Registration")

    def test_invalid_workshop_boolean(self):
        with self.assertRaises(ValueError):
            create_registration("Test Participant","s",1,"yes",True)

    def test_invalid_evening_boolean(self):
        with self.assertRaises(ValueError):
            create_registration("Test Participant","s",1,True,"no")

    def test_all_84_registration_combinations(self):
        """
        Verify every valid combination of participant type,
        registration day, workshop selection, and evening session.

        Expected values are calculated independently from the
        application functions.
        """

        participant_types = ["s", "e", "g"]
        registration_days = range(1, 8)
        workshop_options = [False, True]
        evening_options = [False, True]

        base_fees = {
            "s": Decimal("45.00"),
            "e": Decimal("70.00"),
            "g": Decimal("95.00")
        }

        combination_count = 0

        for ptype, day, workshop, evening in product(participant_types,registration_days,workshop_options,evening_options):
            with self.subTest(participant_type=ptype,day=day,workshop=workshop,evening=evening):

                registration = create_registration("Test Participant",ptype,day,workshop,evening)
                expected_base = base_fees[ptype]

                # Independently calculate expected discount
                if ptype == "s" and day <= 2:
                    expected_discount = Decimal("9.00")

                elif ptype == "e" and day <= 3:
                    expected_discount = Decimal("7.00")

                else:
                    expected_discount = Decimal("0.00")

                # Independently calculate workshop fee
                expected_workshop = (Decimal("30.00")
                    if workshop
                    else Decimal("0.00")
                )

                # Independently calculate parking fee
                if not evening:
                    expected_parking = Decimal("0.00")
                elif workshop and ptype in ["s", "e"]:
                    expected_parking = Decimal("0.00")
                else:
                    expected_parking = Decimal("12.00")

                expected_total = (
                    expected_base
                    - expected_discount
                    + expected_workshop
                    + expected_parking
                )

                # Independently determine category
                if expected_total <= Decimal("60.00"):
                    expected_category = "Budget Registration"

                elif expected_total <= Decimal("100.00"):
                    expected_category = "Standard Registration"

                else:
                    expected_category = "Premium Registration"

                # Compare actual results against expected results
                self.assertEqual(registration.base_fee,expected_base)
                self.assertEqual(registration.discount,expected_discount)
                self.assertEqual(registration.workshop_fee,expected_workshop)
                self.assertEqual(registration.parking_fee,expected_parking)
                self.assertEqual(registration.total_fee,expected_total)
                self.assertEqual(registration.registration_category,expected_category)
                combination_count += 1

        self.assertEqual(combination_count, 84)

if __name__ == "__main__":
    unittest.main()
