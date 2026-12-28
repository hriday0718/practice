
# STUDENT MARKS & MATHEMATICAL OPERATIONS SYSTEM

# 1. Variables and User Input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

mark1 = float(input("Enter marks in Subject 1: "))
mark2 = float(input("Enter marks in Subject 2: "))

# 2. Different Data Types
student_name = name
student_age = age
is_student = True
extra_info = None

print("\n--- DATA TYPES ---")

print(type(student_name))
print(type(student_age))
print(type(mark1))
print(type(is_student))
print(type(extra_info))

# 3. Arithmetic Operators
print("\n--- ARITHMETIC OPERATORS ---")

print("Addition:", mark1 + mark2)
print("Subtraction:", mark1 - mark2)
print("Multiplication:", mark1 * mark2)
print("Division:", mark1 / mark2)
print("Floor Division:", mark1 // mark2)
print("Modulus:", mark1 % mark2)
print("Exponent:", mark1 ** 2)

# 4. Assignment Operators
print("\n--- ASSIGNMENT OPERATORS ---")

total = mark1

total += mark2
print("After += :", total)

total -= 5
print("After -= :", total)

total *= 2
print("After *= :", total)

total /= 2
print("After /= :", total)

# 5. Comparison Operators
print("\n--- COMPARISON OPERATORS ---")

print("Equal:", mark1 == mark2)
print("Not Equal:", mark1 != mark2)
print("Greater:", mark1 > mark2)
print("Smaller:", mark1 < mark2)
print("Greater or Equal:", mark1 >= mark2)
print("Smaller or Equal:", mark1 <= mark2)

# 6. Logical Operators
print("\n--- LOGICAL OPERATORS ---")

print("Both marks above 40:", mark1 >= 40 and mark2 >= 40)

print("At least one mark above 90:",
      mark1 > 90 or mark2 > 90)

print("Marks are not equal:", not (mark1 == mark2))

# 7. Average Calculation
average = (mark1 + mark2) / 2

print("\n--- FINAL RESULT ---")
print("Student:", name)
print("Age:", age)
print("Average Marks:", average)

# 8. Typecasting Demonstration
print("\n--- TYPECASTING ---")

number = 100

print("Integer to Float:", float(number))
print("Integer to String:", str(number))
print("String to Integer:", int("200"))

print("PROGRAM COMPLETED")
