# VLSI Design Internship – Task 01: Specify Logic

## Project Overview
This project implements and validates a simulated digital controller using the supplied practice dataset.

## Objective
- Analyze the supplied input data.
- Develop a complete truth table.
- Derive the Boolean logic expression.
- Implement the logic using Python.
- Validate the output with test cases.

## Inputs
- Reset
- Enable
- Input A
- Input B

## Boolean Expression

`Y = NOT(Reset) AND Enable AND Input A AND Input B`

## Project Files

All files are stored in the root directory of this GitHub repository.

| File | Description |
|---|---|
| `practice-data.csv` | Supplied practice dataset |
| `data-dictionary.csv` | Input field descriptions |
| `truth-table.csv` | Complete 16-row truth table |
| `validate.py` | Python logic and validation program |
| `validation-template.csv` | Validation test records |
| `validation-results.png` | Screenshot of validation results |
| `project-report.md` | Detailed project report |

## Validation
Three test cases were performed:
1. Normal input condition.
2. Missing input validation.
3. Invalid binary input validation.

## Assumptions
- All inputs are binary (0 or 1).
- Reset is active-high.
- The reset input forces the output to zero.
- Clock behavior is not implemented in this simulation.

## Limitations
This is a software-based logic simulation. It does not represent a physically implemented hardware circuit or timing verification.

## Tools Used
- Python 3.13
- Visual Studio Code
- GitHub

## Conclusion
The simulated digital controller was implemented using the inferred Boolean expression and tested with validation cases. The project includes the truth table, source code, validation evidence, and documentation.
