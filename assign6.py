# Code Optimization for Three Address Code (TAC)

def optimize_TAC(tac):
    optimized = []
    constants = {}

    for line in tac:
        parts = line.split()

        # Handle assignment like a = 5
        if len(parts) == 3 and parts[1] == '=':
            var = parts[0]
            val = parts[2]

            if val.isdigit():
                constants[var] = int(val)
                optimized.append(line)
            else:
                if val in constants:
                    val = str(constants[val])
                optimized.append(f"{var} = {val}")

        # Handle expressions like t1 = 2 + 3
        elif len(parts) == 5:
            var = parts[0]
            op1 = parts[2]
            operator = parts[3]
            op2 = parts[4]

            # Constant Propagation
            if op1 in constants:
                op1 = str(constants[op1])
            if op2 in constants:
                op2 = str(constants[op2])

            # Constant Folding
            if op1.isdigit() and op2.isdigit():
                result = eval(op1 + operator + op2)
                constants[var] = result
                optimized.append(f"{var} = {result}")
            else:
                optimized.append(f"{var} = {op1} {operator} {op2}")

        else:
            optimized.append(line)

    # Dead Code Elimination (simple version)
    used = set()
    for line in optimized:
        parts = line.split()
        if len(parts) > 2:
            used.update(parts[2:])

    final_code = []
    for line in optimized:
        var = line.split()[0]
        if var in used or '=' not in line:
            final_code.append(line)

    return final_code


# Input TAC
print("Enter Three Address Code (type 'end' to stop):")
tac = []
while True:
    line = input()
    if line.lower() == "end":
        break
    tac.append(line)

# Optimize
result = optimize_TAC(tac)

# Output
print("\nOptimized Code:")
for line in result:
    print(line)