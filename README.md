# VLSI Design Internship – Task 01
## Specify Logic

### 1. Project Overview
This project develops and validates a simple digital controller using a Boolean logic function.

### 2. Input Parameters
- reset
- enable
- input_a
- input_b

### 3. Boolean Logic
The output is:

Y = NOT(reset) AND enable AND input_a AND input_b

### 4. Tools Used
- Visual Studio Code
- Python 3.13.0
- CSV files

### 5. Assumptions
- All inputs are binary (0 or 1).
- Reset is active-high.
- Reset has priority over enable.
- The truth table represents combinational logic.
- Clock behavior and output registration are not specified in the supplied practice data.

### 6. Validation Tests
1. Normal input: Expected output = 1.
2. Missing input: Input is rejected.
3. Invalid input: Non-binary value is rejected.

### 7. Limitations
The supplied practice data does not specify clock frequency, clock edge, or synchronous/asynchronous reset behavior.

### 8. Conclusion
The Boolean logic was implemented in Python and three validation tests were executed successfully.
