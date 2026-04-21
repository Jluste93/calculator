import sys

print("This program operates as a Calculator\n")


print('What operation are you trying to perform? addition, subtraction, multiplication, or division?\n')

while True:
    allowedOperations = {"addition", "subtraction", "multiplication", "division"}
    choice = input("Enter Operation\n").lower()    #.lower takes what the customer enters and returns letters into lowercase

    if choice not in allowedOperations: #This will check for incorrect choice
        print("INVALID")
        continue
        # Need to figure out something for if it is blank

    num1 = float(input("Enter 1st number:"))
    num2 = float(input("Enter 2nd number:"))

    if choice == "addition":
        print(num1, "+" , num2, "=", (num1+num2))

    elif choice == "subtraction":
        print(num1, "-" , num2, "=", (num1-num2))

    elif choice == "multiplication":
        print(num1, "*" , num2, "=", (num1*num2))

    elif choice == "division":

        if num2 == 0:
            print("denominator is zero")
        else:
            print(num1, "/" , num2, "=", (num1/num2))


