# VLSI Design Internship – Task 01
## Project Report: Specify Logic

### 1. Project Objective
To identify and implement the Boolean logic of a simulated digital controller using the supplied synthetic practice dataset.

### 2. Input Data
The project uses:
- `practice-data.csv`
- `data-dictionary.csv`

The dataset contains 16 records and four binary logic inputs.

### 3. Input Parameters
- Reset
- Enable
- Input A
- Input B

Each input accepts binary values (0 or 1).

### 4. Logic Derivation
Based on the supplied practice dataset, the output is HIGH only when:
- Reset = 0
- Enable = 1
- Input A = 1
- Input B = 1

The inferred Boolean expression is:

`Y = NOT(Reset) AND Enable AND Input A AND Input B`

This expression is inferred from the supplied practice data, not from an independent hardware specification.

### 5. Truth Table
A truth table containing all 16 possible combinations of the four binary inputs was created.

Refer to `truth-table.csv` in the repository root.

### 6. Software Implementation
Python 3.13 was used to implement the controller logic.

The Python program is available in `validate.py` in the repository root.

The program checks:
- Normal binary inputs.
- Missing input values.
- Invalid input values.

### 7. Validation Results

| Test | Expected Result | Observed Result | Status |
|---|---|---|---|
| Normal input | 1 | 1 | PASS |
| Missing input | Rejected | Missing input | PASS |
| Invalid input | Rejected | Inputs must be binary | PASS |

Validation evidence is available in `validation-results.png`.

### 8. Assumptions
- All inputs are binary.
- Reset is assumed to be active-high.
- Reset forces the output to zero.
- The logic is treated as combinational.
- Clock frequency and clock-edge behavior are not specified in the supplied dataset.
- Synchronous or asynchronous reset behavior is not implemented.

### 9. Tools Used
- Python 3.13
- Visual Studio Code
- GitHub

### 10. Limitations
- This project is a software-based simulation.
- No physical hardware implementation was performed.
- No FPGA or ASIC implementation was performed.
- Timing characteristics and clock behavior were not verified.
- The Boolean expression is inferred from the supplied practice dataset.

### 11. Conclusion
The simulated digital controller was specified using the supplied dataset. A complete truth table was prepared, the Boolean expression was implemented in Python, and three validation cases were successfully executed.

The repository contains the input data, truth table, Python source code, validation evidence, and project documentation.
