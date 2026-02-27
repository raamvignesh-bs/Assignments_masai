a = int(input("Enter the first number : "))
b = int(input("Enter the second number : "))
operator = input("Enter operator (+,-,*,/): ")

c = None

if operator == "+":
    c = a+b
elif operator == "-":
    c = a-b
elif operator == "*":
    c = a * b
elif operator == "/":
    if b == 0:
        print("Can't divide by 0")
    else:
        c = round(a / b ,2)
        
if c is not None:
    print(f"Result: {c}")
    if c > 0:
        print("Positive")
    elif c < 0:
        print("Negative")
    else:
        print("Zero")