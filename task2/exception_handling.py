
# YuvaIntern Task 2
# Python Exception Handling

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

else:
    print("Division Result:", result)

finally:
    print("Program execution completed.")
