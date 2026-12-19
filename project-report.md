# VLSI Design Internship – Task 01: Project Report

## 1. Project Title
Specify Logic – Simulated Digital Controller

## 2. Objective
The objective is to analyze the supplied practice dataset, derive the digital controller logic, prepare a truth table, implement the logic in Python, and validate the results.

## 3. Input Parameters
- Reset
- Enable
- Input A
- Input B

Each input is binary (0 or 1).

## 4. Logic Derivation
Based on the supplied practice dataset, the output is HIGH only when:
- Reset = 0
- Enable = 1
- Input A = 1
- Input B = 1

The inferred Boolean expression is:

`Y = NOT(Reset) AND Enable AND Input A AND Input B`

This expression is inferred from the supplied practice data, not from an independent hardware specification.

## 5. Truth Table
The truth table contains all 16 possible combinations of the four binary inputs.

The output is 1 only for the combination Reset = 0, Enable = 1, Input A = 1, Input B = 1. All other combinations produce 0.

Refer to `truth-table.csv` in the repository root.

## 6. Implementation
The logic was implemented in Python using a controller function.

The program checks:
- Normal binary inputs.
- Missing input values.
- Invalid input values.

Refer to `validate.py` in the repository root.

## 7. Validation Results

| Test | Expected Result | Observed Result | Status |
|---|---|---|---|
| Normal input | 1 | 1 | PASS |
| Missing input | Rejected | Missing input | PASS |
| Invalid input | Rejected | Inputs must be binary | PASS |

Validation evidence is available in `validation-results.png`.

## 8. Assumptions
- Inputs are binary.
- Reset is active-high.
- Reset forces the output to zero.
- This is a combinational software simulation.
- No clock edge or timing behavior is implemented because these details were not specified in the supplied data.

## 9. Tools Used
- Python 3.13
- Visual Studio Code
- GitHub

## 10. Limitations
- The project is a software simulation, not a physical hardware implementation.
- No FPGA or ASIC implementation was performed.
- Timing characteristics and clock behavior were not verified.
- The Boolean expression is inferred from the practice dataset.

## 11. Conclusion
The simulated digital controller was successfully specified using the supplied dataset. A complete truth table was prepared, the Boolean expression was implemented in Python, and three validation cases were performed.

The repository contains the source data, truth table, Python program, validation evidence, and project documentation.
