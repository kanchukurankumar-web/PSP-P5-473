# Recursive Approach
def power_recursive(base, exp):
    if exp == 0:
        return 1
    else:
        return base * power_recursive(base, exp - 1)

# Iterative Approach
def power_iterative(base, exp):
    result = 1
    for i in range(exp):
        result = result * base
    return result

base = int(input("Enter base: "))
exp = int(input("Enter exponent: "))
print("Recursive Power =", power_recursive(base, exp))
print("Iterative Power =", power_iterative(base, exp))