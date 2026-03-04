numone = float(input("first number: "))
numtwo = float(input("second number: "))

print("1 - addition")
print("2 - subtraction")
print("3 - multiplication")
print("4 - division")

operation = input("select an operation to use: ")

if operation == "1":
    calculation = numone + numtwo
    print(calculation)
elif operation == "2":
    calculation = numone - numtwo
    print(calculation)
elif operation == "3":
    calculation = numone * numtwo
    print(calculation)
elif operation == "4":
    calculation = numone / numtwo
    if numtwo == 0:
        print("error: divided by zero")
    else: print(calculation)
else: print("invalid number")