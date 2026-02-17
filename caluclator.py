'''
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))

c = a + b
print(c)
d = a - b
print(d)
e = a * b
print(e)
f = a / b
print(f)

print("The sum of " + str(a) + " and " + str(b) + " is: " + str(c))
print("The difference of " + str(a) + " and " + str(b) + " is: " + str(d))
print("The product of " + str(a) + " and " + str(b) + " is: " + str(e))
print("The quotient of " + str(a) + " and " + str(b) + " is: " + str(f))

print(type(f))
'''

print("=== Calculator ===")

num1 = float(input("Enter first number : "))
operator = input("Enter operator (+, -, *, /) : ")
num2 = float(input("Enter second number : ")) 

if operator == "+":
    result = num1 + num2
    print("Result: " + str(result))
elif operator == "-":
    result = num1 - num2
    print("Result: " + str(result))
elif operator == "*":
    result = num1 * num2
    print("Result: " + str(result))
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result: " + str(result))
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operator. Please use +, -, *, or /.")

print("=== Calculator Ended ===")