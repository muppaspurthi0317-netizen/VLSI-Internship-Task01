# VLSI Design Internship – Task 01: Specify Logic

## 1. Project Overview
This project focuses on specifying and validating a simulated digital controller using the supplied synthetic practice dataset.

## 2. Project Objective
- Analyze the supplied practice dataset.
- Identify the relationship between inputs and output.
- Develop a complete truth table.
- Derive the Boolean logic expression.
- Implement the logic using Python.
- Perform validation tests and document the results.

## 3. Input Parameters

The controller uses four binary inputs:

| Input | Description |
|---|---|
| Reset | Active-high reset input |
| Enable | Enables the controller |
| Input A | First logic input |
| Input B | Second logic input |

## 4. Boolean Logic

Based on the supplied practice dataset, the output is HIGH only when Reset = 0 and all other inputs are 1.

**Boolean expression:**

`Y = NOT(Reset) AND Enable AND Input A AND Input B`

This logic is inferred from the supplied practice data.

## 5. Repository Files

All project files are stored in the repository's root directory.

| File | Description |
|---|---|
| `practice-data.csv` | Supplied synthetic practice dataset |
| `data-dictionary.csv` | Description of dataset fields |
| `truth-table.csv.txt` | Complete 16-row truth table |
| `validate.py` | Python implementation and validation tests |
| `validation-template.csv` | Validation test records |
| `validation-results.png.png` | Screenshot of validation results |
| `project-report.md` | Detailed project report |

## 6. Implementation

The controller logic was implemented using Python 3.13.0 in Visual Studio Code.

The program checks:
- Valid binary inputs.
- Missing input values.
- Invalid non-binary input values.

## 7. Validation Results

Three validation cases were performed:

| Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|
| Normal input | 1 | 1 | PASS |
| Missing input | Rejected | Missing input | PASS |
| Invalid input | Rejected | Inputs must be binary | PASS |

The validation screenshot is included in the repository.

## 8. Assumptions
- All inputs are binary (0 or 1).
- Reset is assumed to be active-high.
- Reset forces the output to zero.
- The logic is treated as combinational.
- Clock frequency and clock-edge behavior are not specified in the supplied dataset.

## 9. Limitations
- This is a software-based logic simulation.
- No physical hardware implementation was performed.
- No FPGA or ASIC implementation was performed.
- Timing characteristics were not verified.
- Synchronous or asynchronous reset behavior was not implemented.
- The Boolean expression is inferred from the supplied practice dataset.

## 10. Tools Used
- Python 3.13.0
- Visual Studio Code
- GitHub
- CSV files

## 11. Conclusion

The simulated digital controller was specified using the supplied practice dataset. A complete truth table was prepared, the Boolean expression was implemented in Python, and three validation cases were successfully executed.

The repository includes the input data, truth table, Python source code, validation evidence, and project documentation.
