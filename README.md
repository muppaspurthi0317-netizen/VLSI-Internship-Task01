# VLSI Design Internship – Task 01: Specify Logic

## 1. Project Overview

This project focuses on specifying and validating a simulated digital controller using the supplied synthetic practice dataset.

## 2. Project Objective

- Analyze the supplied practice dataset.
- Identify the relationship between input signals and output.
- Derive the Boolean logic expression.
- Develop a complete truth table.
- Implement the controller logic using Python.
- Perform validation tests and document the results.

## 3. Input Parameters

The digital controller uses four binary inputs:

| Input | Description |
|---|---|
| reset | Reset signal |
| enable | Enable signal |
| input_a | First input signal |
| input_b | Second input signal |

The output is represented by `Y`.

## 4. Boolean Logic Derivation

Based on the supplied practice dataset, the output is HIGH only when:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

**Boolean Expression:**

`Y = NOT(reset) AND enable AND input_a AND input_b`

This expression is inferred from the supplied synthetic practice dataset.

## 5. Truth Table

A complete truth table containing all 16 possible combinations of the four binary inputs was prepared.

The truth table is included in:

`truth-table.csv.txt`

## 6. Python Implementation

The controller logic was implemented using Python 3.13.0 in Visual Studio Code.

Source file: `validate.py`

The program performs the following operations:

- Checks whether inputs are provided.
- Validates that all inputs are binary (0 or 1).
- Calculates the controller output using the Boolean expression.

## 7. Validation and Testing

Three validation cases were executed.

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Normal input | 1 | 1 |
| Missing input | Rejected | Missing input |
| Invalid input | Rejected | Inputs must be binary |

All three test cases produced the expected results.

Validation records: `validation-template.csv`

Execution evidence: `validation-results.png.png`

## 8. Assumptions

- All inputs are binary (0 or 1).
- Reset is treated as active-high.
- Reset forces the output to zero.
- The logic is treated as combinational.
- Clock frequency and clock-edge behavior are not specified in the supplied practice dataset.

## 9. Limitations

- This project is a software-based logic simulation.
- No physical hardware implementation was performed.
- No FPGA or ASIC implementation was performed.
- Clock timing behavior was not verified.
- Synchronous or asynchronous reset behavior was not implemented.
- The Boolean expression is inferred from the supplied practice dataset.

## 10. Tools Used

- Python 3.13.0
- Visual Studio Code
- GitHub
- CSV files

## 11. Conclusion

The simulated digital controller was specified using the supplied practice dataset. The Boolean expression was derived and implemented using Python. A complete truth table was prepared, and three validation cases were successfully executed.

The repository contains the input dataset, data dictionary, truth table, Python implementation, validation records, execution evidence, and project report.
