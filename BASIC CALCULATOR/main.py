number1 = float(input("enter the first number :"))
number2 = float(input("enter the second number :"))

operation = input("choose operation (+ , - , * or /):")

if operation == "+":
    result = number1+number2

elif operation == "-":
    result = number1-number2

elif operation == "*":
    result = number1*number2

elif operation == "/":
    if number2 != 0:
     result = number1/number2
    else: print("cannot be divided by 0 ")
else:result("invalid operation try again")
print("Results", result)