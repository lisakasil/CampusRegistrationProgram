"""
CCSU Campus Event Registration System
Command-line user interface.

This module handles participant input, registration
processing, and display of registration results.

Registration calculations and business rules are
maintained separately in registration.py.
"""

from registration import (
    create_registration,
    validate_name,
    validate_participant_type,
    validate_registration_day,
    validate_yes_no
)

# INPUT VALIDATION AND COLLECTION
def get_valid_input(prompt: str, validation_function):
    """
    Prompt the user until a valid response is entered.

    Args:
        prompt: Message displayed to the user.
        validation_function: Function used to validate input.

    Returns:
        The validated and converted input value.
    """

    while True:
        try:
            user_input = input(prompt)
            return validation_function(user_input)
        except ValueError as error:
            print(f"\nInvalid input: {error}")
            print("Please try again.\n")

# COLLECT REGISTRATION INFORMATION
def collect_registration_information() -> dict:
    """
    Collect and validate participant registration details.

    Returns:
        Dictionary containing validated registration inputs.
    """
    print("\n" + "-" * 55)
    print("PARTICIPANT REGISTRATION")
    print("-" * 55)

    name = get_valid_input("Enter participant name: ",validate_name)
    print("\nParticipant Types:")
    print("  S - Student")
    print("  E - Employee")
    print("  G - Guest")

    participant_type = get_valid_input("\nSelect participant type (s/e/g): ",validate_participant_type)
    registration_day = get_valid_input("Enter registration day (1-7): ",validate_registration_day)
    workshop_selected = get_valid_input("Attend optional workshop? (y/n): ",validate_yes_no)
    evening_selected = get_valid_input("Attend evening session? (y/n): ",validate_yes_no)

    return {
        "name": name,
        "participant_type": participant_type,
        "registration_day": registration_day,
        "workshop_selected": workshop_selected,
        "evening_selected": evening_selected
    }

# DISPLAY REGISTRATION SUMMARY
def display_registration(registration) -> None:
    """
    Display an itemized registration cost summary.
    """
    print("\n" + "=" * 55)
    print("CCSU CAMPUS EVENT REGISTRATION SUMMARY")
    print("=" * 55)
    print(f"Participant Name: {registration.participant_name}")
    print(f"Participant Type: {registration.participant_type}")
    print(f"Registration Day: {registration.registration_day}")

    workshop_status = ("Yes" if registration.workshop_selected else "No")
    evening_status = ("Yes" if registration.evening_selected else "No")

    print(f"Workshop Selected: {workshop_status}")
    print(f"Evening Session: {evening_status}")
    print("-" * 55)
    print(f"{'Base Registration Fee:':35}"
        f"${registration.base_fee:>10,.2f}"
    )

    print(
        f"{'Early Registration Discount:':35}"
        f"-${registration.discount:>9,.2f}"
    )

    print(
        f"{'Workshop Fee:':35}"
        f"${registration.workshop_fee:>10,.2f}"
    )

    print(
        f"{'Evening Parking Fee:':35}"
        f"${registration.parking_fee:>10,.2f}"
    )

    print("-" * 55)

    print(
        f"{'FINAL REGISTRATION COST:':35}"
        f"${registration.total_fee:>10,.2f}"
    )

    print(
        f"\nRegistration Category: "
        f"{registration.registration_category}"
    )

    print("=" * 55)

# PROCESS REGISTRATION
def process_registration() -> None:
    """
    Collect participant information, calculate registration
    fees, and display the registration summary.
    """
    registration_data = collect_registration_information()
    registration = create_registration(
        name=registration_data["name"],
        participant_type=registration_data["participant_type"],
        registration_day=registration_data["registration_day"],
        workshop_selected=registration_data["workshop_selected"],
        evening_selected=registration_data["evening_selected"]
    )

    display_registration(registration)
    print("\nRegistration calculation completed successfully.")
    print("Note: Registration information has not been saved.")


# MAIN APPLICATION
def main() -> None:
    """
    Run the CCSU Campus Event Registration System.
    """

    print("\n" + "=" * 55)
    print("WELCOME TO THE CCSU CAMPUS EVENT REGISTRATION SYSTEM")
    print("=" * 55)
    print("\nThis application calculates registration costs")
    print("for CCSU professional development events.")
    print("\nRegistration fees:")
    print("  Student:  $45.00")
    print("  Employee: $70.00")
    print("  Guest:    $95.00")
    print("\nOptional workshop: $30.00")
    print("Evening parking:   $12.00")
    print("Discounts and parking waivers may apply.")

    while True:
        process_registration()
        another_registration = get_valid_input(
            "\nWould you like to calculate another registration? "
            "(y/n): ",
            validate_yes_no
        )

        if not another_registration:
            print("\nThank you for using the CCSU Registration System!")
            print("Goodbye!\n")
            break


# APPLICATION ENTRY POINT
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nApplication closed by user.")
