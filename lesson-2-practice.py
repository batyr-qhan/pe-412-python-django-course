# Практическая работа №04: Управляющие выражения. Блоки, условия, циклы

# Задание 1

# first_int = int(input("Enter a number: "))
# second_int = int(input("Enter a number: "))

# if first_int > second_int:
#     print("The first number is greater than the second.")
# elif first_int < second_int:
#     print("The second number is greater than the first.")
# else:
#     print("Both numbers are equal.")

# Задание 2

# first_val = int(input("first value: "))
# second_val = int(input("second value: "))
# third_val = int(input("third value: "))

# if first_val + second_val > third_val:
#     print("true")
# else: print("false")

# Задание 3

# first_int = int(input("first int: "))
# second_int = int(input("second int: "))

# if first_int % 2 == 0:
#     print("true")
# else:
#     print("false")

# Задание 5

# day_of_week = int(input("day of week: "))

# if day_of_week >= 1 and day_of_week <= 5:
#     print("week day")
# elif day_of_week >= 6 and day_of_week <= 7:
#     print("weekend")
# else:
#     print("wrong number")


# ЦИКЛЫ

# Задание 1

# power = 0
# while power <= 20:
#     print(2**power)
#     power += 1

# print("Loop Finished")

# Task 3 - Keep asking for numbers until user inputs 0

# numbers = []

# while True:
#     user_input = int(input("Enter a number (0 to stop): "))

#     if user_input == 0:
#         print("You entered 0. Stopping...")
#         break
#     else:
#         numbers.append(user_input)
#         print(f"Added {user_input} to the list.")

# print(f"Numbers entered: {numbers}")
# if numbers:
#     print(f"Sum of all numbers: {sum(numbers)}")
#     print(f"Average: {sum(numbers) / len(numbers):.2f}")
# else:
#     print("No numbers were entered.")

# For Loop Task 1

# a = int(input("Enter a number: "))
# b = int(input("Enter a number: "))

# all_nums = []
# odd_nums = []
# even_nums = []

# for i in range(a, b + 1):
#     all_nums.append(i)
#     if i % 2 == 0:
#         even_nums.append(i)
#     elif i % 2 != 0:
#         odd_nums.append(i)

# all_reverse_nums = all_nums[::-1]  

# print("All numbers:", all_nums)
# print("Odd numbers:", odd_nums)
# print("Even numbers:", even_nums)
# print("Reversed numbers:", all_reverse_nums)

# Task 