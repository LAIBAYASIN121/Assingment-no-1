Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # Program 1: Leap Year Checker
... year = int(input("Enter a year: "))
... 
... if (year % 400 == 0) or ((year % 4 == 0) and (year % 100 != 0)):
...     print(year, "is a leap year.")
... else:
...     print(year, "is not a leap year.")
... 
...     
... # Program 2: Simple Calculator
... num1 = float(input("Enter first number: "))
... num2 = float(input("Enter second number: "))
... operator = input("Enter operator (+, -, *, /): ")
... 
... if operator == "+" or operator == "-" or operator == "*" or operator == "/":
...     if operator == "+":
...         print("Result:", num1 + num2)
...     elif operator == "-":
...         print("Result:", num1 - num2)
...     elif operator == "*":
...         print("Result:", num1 * num2)
...     elif operator == "/" and num2 != 0:
...         print("Result:", num1 / num2)
...     elif operator == "/" and num2 == 0:
...         print("Error: Division by zero is not allowed.")
... else:
...     print("Invalid operator!")
... 
...     
... # Program 3: Grading System
... marks = int(input("Enter student's marks: "))
... 
... if marks >= 85:
...     print("Grade: A")
... elif marks >= 70 and marks <= 84:
...     print("Grade: B")
... elif marks >= 50 and marks <= 69:
...     print("Grade: C")
... elif marks < 50:
...     print("Grade: F")
