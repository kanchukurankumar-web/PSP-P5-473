# Recursive Approach
def fib_recursive(n):
    if n <= 1:
        return n
    else:
        return fib_recursive(n-1) + fib_recursive(n-2)

# Iterative Approach
def fib_iterative(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

n = int(input("Enter number of terms: "))
print("Recursive Series:")
for i in range(n):
    print(fib_recursive(i), end=" ")
print("\nIterative Series:")
fib_iterative(n)