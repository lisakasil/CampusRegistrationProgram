# Campus Registration Program
A simple campus registration program for CCSU.

Instructions:
You have unlimited attempts to submit the assignment. Your last attempt will be graded.  Before submitting, run ypur code to see if it works properly.



You must use the concepts we covered in class only. Do not use def, for, while. "



Problem Campus Event Registration program

CCSU is organizing a professional development event. The registration cost depends on the participant type, registration day, workshop selection, and evening-session selection.

Write a Python program that calculates and displays the participant’s final registration cost.

Collect the Registration Information
Prompt the user to enter:

Participant name
Participant type: s for student, e for employee, or g for guest
Registration day as a number from 1 through 7
Workshop selection: y for yes or n for no
Evening-session selection: y for yes or n for no
Determine the Base Registration Fee
Use an if/elif/else decision structure to determine the base registration fee:

If the participant is a student (s), the base registration fee is $45.00.
If the participant is an employee (e), the base registration fee is $70.00.
Otherwise, the participant is a guest (g), and the base registration fee is $95.00.
Determine the Early-Registration Discount
Only one early-registration discount may be applied:

A student who registers on Day 1 or Day 2 receives a discount equal to 20% of the base registration fee.
An employee who registers on Day 1, Day 2, or Day 3 receives a discount equal to 10% of the base registration fee.
Guests do not receive an early-registration discount.
The discount applies only to the base registration fee.

Determine the Workshop Fee
Add $30.00 if the participant selects the optional workshop.
Otherwise, the workshop fee is $0.00.
Determine the Evening Parking Fee
The evening parking fee is normally $12.00.

The parking fee is waived when all the following conditions are satisfied:

The participant attends the evening session.
The participant selects the workshop.
The participant is either a student or an employee.
Additional rules:

A guest attending the evening session must pay the $12.00 parking fee.
A participant who does not attend the evening session pays no parking fee.
Your parking decision must use a compound Boolean expression containing both and and or.

Calculate the Final Registration Cost
Calculate the final registration cost using:

final registration cost = base registration fee − early-registration discount + workshop fee + evening parking fee

Determine the Registration Category
Use an if/elif/else decision structure to determine the registration category:

If the final registration cost is $60.00 or less, classify it as Budget Registration.
If the final registration cost is more than $60.00 but not more than $100.00, classify it as Standard Registration.
Otherwise, classify it as Premium Registration.
Required Output
After collecting the five inputs, display the following eight results:

Participant name
Participant type
Base registration fee
Early-registration discount
Workshop fee
Evening parking fee
Final registration cost
Registration category
The input prompts are not counted as output results.

Display all monetary amounts with two decimal places.

Example Program Run
Enter participant name: armouss

Enter s for student, e for employee, or g for guest: s

Enter registration day (1-7): 1

Attend the optional workshop (y/n)? y

Attend the evening session (y/n)? y

 

Participant: armouss

Participant type: Student

Base registration fee: $45.00

Early-registration discount: $9.00

Workshop fee: $30.00

Evening parking fee: $0.00

Final registration cost: $66.00

Registration category: Standard Registration
