a = input("enter a no")
b = input("enter b no")
c = input("enter c no")
if (a >= b) and (a >= c ):
    print(a, "is greater")
elif (b >= a) and (b >= c):
    print(b, "is greater")
else:    
    print(c, "is greater")