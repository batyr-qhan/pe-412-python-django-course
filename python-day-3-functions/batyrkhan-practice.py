# Task 1

# def sumFunc(a, b):
#     sum = a + b

#     max = 0;
#     min = 0;

#     if a > b:
#         max = a
#         min = b
#     else:
#         max = b
#         min = a

#     diff = max - min;

#     return f"the sum is {sum}, the difference is {diff}"


# print(sumFunc(2, 9))

# def calculate_sum_and_difference(a, b):
#     """Calculate sum and absolute difference of two numbers."""
#     sum_result = a + b
#     difference = abs(a - b)  # abs() gives absolute difference

#     return f"the sum is {sum_result}, the difference is {difference}"

# print(calculate_sum_and_difference(2, 9))

# Task 3

# def powerFunc(a, n):
#     if a == 0:
#         return 0

#     if n == 0 or a == 1:
#         return 1

#     if n == 1:
#         return a

#     result = a
#     count = 0

#     while count < n - 1:
#         result *= a
#         count += 1

#     return result


# a = int(input("input num: "))
# n = int(input("input power num: "))

# print(powerFunc(a, n))


# def powerFunc(a, n):
#     """Calculate a raised to the power of n (a^n)."""

#     # Handle special cases
#     if n == 0:
#         return 1  # Any number to the power of 0 is 1 (except 0^0 which is debated)

#     if a == 0:
#         return 0 if n > 0 else float("inf")  # 0^negative = infinity

#     if a == 1:
#         return 1  # 1 to any power is 1

#     if n == 1:
#         return a

#     # Handle negative exponents
#     if n < 0:
#         return 1 / powerFunc(a, -n)

#     # Calculate positive integer powers
#     result = 1
#     for _ in range(n):
#         result *= a

#     return result
