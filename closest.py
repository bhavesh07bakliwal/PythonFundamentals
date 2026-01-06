n = 13
m = 4

q = n // m

num1 = m * q
num2 = m * (q + 1)

if abs(n - num1) < abs(n - num2):
    print(num1)
elif abs(n - num1) > abs(n - num2):
    print(num2)
else:
    if abs(num1) > abs(num2):
        print(num1)
    else:
        print(num2)