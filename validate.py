
def controller(reset, enable, input_a, input_b):

    values = [reset, enable, input_a, input_b]

    if any(v is None for v in values):
        raise ValueError("Missing input")

    if any(v not in (0, 1) for v in values):
        raise ValueError("Inputs must be binary")

    return (1 - reset) * enable * input_a * input_b


# Test 1: Normal input
print("Test 1:", controller(0, 1, 1, 1))

# Test 2: Missing input
try:
    controller(0, 1, 1, None)
except ValueError as error:
    print("Test 2:", error)

# Test 3: Invalid input
try:
    controller(0, 1, 2, 1)
except ValueError as error:
    print("Test 3:", error)
