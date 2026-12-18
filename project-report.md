# VLSI Design Internship – Task 01
## Project Report: Specify Logic

### 1. Objective
To identify and implement the Boolean logic of a simulated digital controller using the supplied synthetic practice data.

### 2. Input Data
The project uses:
- practice-data.csv
- data-dictionary.csv

The dataset contains 16 test records and four binary logic inputs.

### 3. Logic Function
The observed output relationship is:

Y = NOT(reset) AND enable AND input_a AND input_b

### 4. Truth Table
A truth table containing all 16 combinations of the four binary inputs was created and saved as `output/truth-table.csv`.

### 5. Software Implementation
Python 3.13.0 was used to implement the controller logic in `validation/validate.py`.

### 6. Validation Results
Three validation cases were executed:

| Test | Expected | Observed | Result |
|---|---|---|---|
| Normal input | 1 | 1 | PASS |
| Missing input | Rejected | Missing input | PASS |
| Invalid input | Rejected | Inputs must be binary | PASS |

### 7. Clock and Reset Assumptions
- Inputs are binary.
- Reset is assumed to be active-high.
- Reset takes priority over enable.
- The Boolean truth table represents combinational logic.
- Clock frequency and clock-edge behavior are not specified in the supplied data.

### 8. Limitations
The supplied practice dataset does not define a clock frequency, clock edge, or whether reset is synchronous or asynchronous.

### 9. Conclusion
The Boolean relationship was implemented in Python. The truth table was prepared and three validation cases were executed successfully.