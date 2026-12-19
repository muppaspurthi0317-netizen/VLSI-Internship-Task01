# VLSI Design Internship – Task 01

## Project Report: Specify Logic

### 1. Project Objective

The objective of this project is to identify, specify, implement, and validate the Boolean logic of a simulated digital controller using the supplied synthetic practice dataset.

### 2. Input Data

The project uses the following supplied files:

- `practice-data.csv`
- `data-dictionary.csv`

The practice dataset contains 16 records representing the possible combinations of four binary input signals.

### 3. Input Parameters

The controller consists of four input signals:

| Input | Description |
|---|---|
| reset | Reset signal |
| enable | Enable signal |
| input_a | First input signal |
| input_b | Second input signal |

Each input accepts a binary value (0 or 1).

The controller produces one output, represented by `Y`.

### 4. Logic Derivation

The supplied practice dataset was analyzed to identify the relationship between the four inputs and the expected output.

The output is HIGH only under the following condition:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

The inferred Boolean expression is:

`Y = NOT(reset) AND enable AND input_a AND input_b`

This expression is inferred from the supplied synthetic practice dataset and is not an independently provided hardware specification.

### 5. Truth Table Development

A complete truth table containing all 16 possible combinations of the four binary inputs was prepared.

The truth table represents the expected output for each input combination.

File: `truth-table.csv.txt`

### 6. Python Implementation

Python 3.13.0 was used to implement the digital controller logic.

The source code is available in:

`validate.py`

The implementation includes:

1. A controller function that accepts four inputs.
2. Missing-input validation.
3. Binary-input validation.
4. Boolean output calculation.

The output is calculated using:

`(1 - reset) * enable * input_a * input_b`

### 7. Validation Results

Three validation tests were executed using the Python implementation.

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | 1 | 1 | PASS |
| T02 | Missing input | Rejected | Missing input | PASS |
| T03 | Invalid input | Rejected | Inputs must be binary | PASS |

The validation records are available in:

`validation-template.csv`

The execution screenshot is available in:

`validation-results.png.png`

### 8. Assumptions

- All four inputs are binary.
- Reset is treated as active-high.
- Reset forces the output to zero.
- The Boolean logic is treated as combinational.
- Clock frequency and clock-edge behavior are not specified in the supplied practice dataset.
- Synchronous or asynchronous reset behavior is not implemented.

### 9. Tools Used

- Python 3.13.0
- Visual Studio Code
- GitHub
- CSV files

### 10. Limitations

- The project is a software-based digital logic simulation.
- No physical hardware implementation was performed.
- No FPGA or ASIC implementation was performed.
- Clock timing and propagation delays were not verified.
- Synchronous and asynchronous reset behavior were not implemented.
- The Boolean expression is inferred from the supplied synthetic practice dataset.

### 11. Conclusion

The digital controller logic was successfully specified using the supplied practice dataset. The Boolean expression was derived, a complete 16-row truth table was prepared, and the logic was implemented using Python.

Three validation cases were executed to check normal input operation, missing input handling, and invalid binary input handling.

The project repository contains the supplied dataset, data dictionary, truth table, Python source code, validation records, execution evidence, and project documentation.
