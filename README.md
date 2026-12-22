# CCSU Campus Event Registration Calculator

### Python | Conditional Logic | Business Rules | Registration Cost Calculation

## Project Overview

The CCSU Campus Event Registration Calculator is a Python-based application developed to calculate registration costs for a professional development event at Central Connecticut State University (CCSU).

The program determines registration fees based on participant classification, registration timing, workshop participation, and evening-session attendance.

Originally developed as an introductory Python programming assignment, this project demonstrates how conditional logic and Boolean expressions can automate business rules and support consistent financial calculations.

The project is being revisited as part of an ongoing effort to expand foundational programming assignments into more complete, practical software applications.

## Project Objectives

The original application was designed to:

- Collect participant registration information.
- Determine registration fees based on participant classification.
- Apply early-registration discounts when applicable.
- Calculate optional workshop and evening parking charges.
- Apply parking fee waivers according to eligibility rules.
- Calculate the final registration cost.
- Classify registrations according to their total cost.
- Display an itemized registration summary.

## Technologies Used

**Current implementation:**
- Python 3
- Standard Python input/output functions
- Conditional statements (`if`, `elif`, `else`)
- Compound Boolean expressions
- Arithmetic operations
- Formatted string literals (f-strings)

The current version uses only standard Python functionality and requires no external libraries.

## Current Features

### Participant Classification

The program supports three participant categories:

| Participant Type | Base Registration Fee |
|---|---:|
| Student | $45.00 |
| Employee | $70.00 |
| Guest | $95.00 |

### Early-Registration Discounts

Discount eligibility depends on participant classification and registration day.

| Participant Type | Eligible Days | Discount |
|---|---|---:|
| Student | Days 1–2 | 20% |
| Employee | Days 1–3 | 10% |
| Guest | Not eligible | 0% |

Discounts apply only to the base registration fee.

### Optional Workshop

Participants may select an optional workshop for an additional $30.00.

### Evening Parking

Evening-session participants are ordinarily charged $12.00 for parking.

Parking is waived when the participant:

1. Attends the evening session.
2. Selects the optional workshop.
3. Is classified as a student or employee.

Guests attending the evening session are always charged the parking fee.

Participants who do not attend the evening session incur no parking charge.

### Registration Cost Calculation

The application calculates the final registration cost using:

**Final Cost = Base Registration Fee − Early-Registration Discount + Workshop Fee + Evening Parking Fee**

### Registration Categories

Registrations are classified according to their final cost.

| Final Cost | Registration Category |
|---|---|
| $60.00 or less | Budget Registration |
| $60.01–$100.00 | Standard Registration |
| Above $100.00 | Premium Registration |

## Example Program Execution

**Sample Input**

- Participant name: Lisa Evans
- Participant type: Student
- Registration day: 1
- Workshop participation: Yes
- Evening session: Yes

**Expected Output**

Participant Name: Lisa Evans

Participant Type: Student

Base Registration Fee: $45.00

Early Registration Discount: $9.00

Workshop Fee: $30.00

Evening Parking Fee: $0.00

Final Registration Cost: $66.00

Registration Category: Standard Registration

The participant receives a 20% early-registration discount and qualifies for complimentary evening parking because the workshop and evening session were selected.

## Running the Application

### Prerequisites

- Python 3 installed on your computer.
- A terminal or Python-compatible development environment.

### Instructions

1. Download or clone the repository.
2. Open the project folder in your preferred Python development environment.
3. Run the Python registration program.
4. Enter the requested participant information.
5. Review the calculated registration summary.

No external packages or API credentials are required.

## Current Limitations

The original implementation was developed under introductory programming constraints that prohibited functions and loops.

Consequently, the current application has several limitations:

- Registration information is not saved.
- Only one registration can be processed per execution.
- The program operates through a command-line interface.
- Input validation is limited.
- Invalid registration-day input may terminate the program.
- Registration fees are hardcoded.
- Existing registrations cannot be searched, edited, or deleted.
- Reporting and analytics are not available.

These limitations provide opportunities for further application development.

## Planned Enhancements

The project is being considered for expansion into a more complete Campus Event Registration Management System.

### Phase 1: Code Modernization

- Refactor the program into reusable functions.
- Implement comprehensive input validation.
- Improve exception handling.
- Separate registration calculations from user interaction.
- Add automated unit tests.

### Phase 2: Graphical User Interface

- Develop a desktop interface using Tkinter.
- Introduce dropdown menus and checkboxes.
- Display itemized registration costs.
- Provide registration confirmation and form-clearing functionality.

### Phase 3: Database Integration

- Integrate SQLite for persistent data storage.
- Generate unique registration identifiers.
- Save and retrieve participant registrations.
- Support registration updates and cancellations.
- Implement search and filtering functionality.

### Phase 4: Reporting and Analytics

- Create administrative registration summaries.
- Analyze registrations by participant type.
- Track workshop and evening-session participation.
- Summarize registration charges and discounts.
- Export registration data to CSV.
- Explore integration with Microsoft Power BI.

### Phase 5: Event Configuration

- Support configurable registration fees.
- Allow administrators to modify discount rules.
- Introduce registration and workshop capacity limits.
- Support reusable event configurations.

These features are planned improvements and are not part of the original implementation.

## Skills Demonstrated

**Current application:**
- Python programming fundamentals
- Conditional logic
- Boolean expressions
- Business-rule implementation
- Financial calculations
- Console input/output
- Requirements-based application development

**Planned expansion:**
- Modular application architecture
- Graphical user interface development
- Relational database integration
- SQL and CRUD operations
- Data validation and error handling
- Automated testing
- Data analysis and reporting
- Business process automation

## Project Background

This application originated as a programming assignment in the Management Information Systems curriculum at Central Connecticut State University.

The original assignment emphasized implementing business rules using foundational Python concepts.

The continued development of this project reflects an interest in applying programming, database management, and business analytics to practical information systems.

## Author

**Lisa Evans**

Management Information Systems Student  
Central Connecticut State University

Academic and professional interests include business systems analysis, data analytics, artificial intelligence, process improvement, and technology-driven business solutions.

## Project Status

**Version:** 1.0  
**Status:** Original coursework implementation completed; modernization planned.

This repository documents the progression from a foundational Python programming assignment toward a more comprehensive event registration management application.
