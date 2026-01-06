a = input("Enter first number: ")
b = input("Enter second number: ")
operation = input("Enter operation (+, -, *, /): ")
if operation == "+":
    result = float(a) + float(b)
    print("Result:", result)
elif operation == "-":
    result = float(a - float(b))
    print("Result:", result)
elif operation == "*":
    print("Result:", float(a) * float(b))
elif operation == "/":
    result = float(a) / float(b)
    print("Result:", result)
else:
    print("Invalid operation")    
