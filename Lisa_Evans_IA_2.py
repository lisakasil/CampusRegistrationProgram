# Collect the Registration Information
# Participant name
name = input('Enter your name: ')

# Participant type: s for student, e for employee, or g for guest
ptype = input('Are you a student, employee, or guest? (s/e/g) ')

# Registration day as a number from 1 through 7
regday = int(input('What day are you registering? (1-7) '))

# Workshop selection: y for yes or n for no
workshopreg = input('Are you attending a workshop? (y/n) ')

# Evening-session selection: y for yes or n for no
eveningreg = input('Will you attend the evening session? (y/n) ')

# Determine the Base Registration Fee with an if/elif/else decision structure
# If the participant is a student (s), the base registration fee is $45.00.
# If the participant is an employee (e), the base registration fee is $70.00.
# Otherwise, the participant is a guest (g), and the base registration fee is $95.00.
if ptype == 's':
    ptype = 'Student'
    baseregfee = 45
elif ptype == 'e':
    ptype = 'Employee'
    baseregfee = 70
else:
    ptype = 'Guest'
    baseregfee = 95

# Determine the Early-Registration Discount
# Only one early-registration discount may be applied:
# A student who registers on Day 1 or Day 2 receives a discount equal to 20% of the base registration fee.
# An employee who registers on Day 1, Day 2, or Day 3 receives a discount equal to 10% of the base registration fee.
# Guests do not receive an early-registration discount.
# The discount applies only to the base registration fee.
if ptype == 'Student' and (1 <= regday <= 2):
    discount = baseregfee * 0.2
elif ptype == 'Employee' and (1 <= regday <= 3):
    discount = baseregfee * 0.1
else:
    discount = 0

# Determine the Workshop Fee
# Add $30.00 if the participant selects the optional workshop.
# Otherwise, the workshop fee is $0.00.
if workshopreg == 'y':
    workshopfee = 30
else:
    workshopfee = 0

# Determine the Evening Parking Fee
# The evening parking fee is normally $12.00.
# The parking fee is waived when all the following conditions are satisfied:
# The participant attends the evening session.
# The participant selects the workshop.
# The participant is either a student or an employee.
# A guest attending the evening session must pay the $12.00 parking fee.
# A participant who does not attend the evening session pays no parking fee.
# Your parking decision must use a compound Boolean expression containing both and and or.
if eveningreg == 'y' and workshopreg == 'y' and (ptype == 'Student' or ptype == 'Employee'):
    eveningfee = 0
elif eveningreg == 'y':
    eveningfee = 12
else:
    eveningfee = 0

# Calculate the Final Registration Cost
# Calculate the final registration cost using:
# final registration cost = base registration fee − early-registration discount + workshop fee + evening parking fee
finalregfee = (baseregfee - discount) + workshopfee + eveningfee

# Determine the Registration Category
# Use an if/elif/else decision structure to determine the registration category:
# If the final registration cost is $60.00 or less, classify it as Budget Registration.
# If the final registration cost is more than $60.00 but not more than $100.00, classify it as Standard Registration.
# Otherwise, classify it as Premium Registration.
if finalregfee <= 60:
    regcat = 'Budget Registration'
elif 60 < finalregfee <= 100:
    regcat = 'Standard Registration'
else:
    regcat = 'Premium Registration'

# Required Output
# After collecting the five inputs, display the following eight results:
# Participant name, Participant type, Base registration fee, Early-registration discount, Workshop fee
# Evening parking fee, Final registration cost, Registration category
# Display all monetary amounts with two decimal places.
print(f'Participant Name:            {name}')
print(f'Participant Type:            {ptype}')
print(f'Base Registration Fee:       ${baseregfee:8.2f}')
print(f'Early Registration Discount: ${discount:8.2f}')
print(f'Workshop Fee:                ${workshopfee:8.2f}')
print(f'Evening Parking Fee:         ${eveningfee:8.2f}')
print(f'Final Registration Cost:     ${finalregfee:8.2f}')
print(f'Registration Category:       {regcat}')