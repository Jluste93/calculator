

print("This program operates as a Calculator\n")

print('What operation are you trying to perform?\n')
print('1 Addition\n')
print('2 Subtraction\n')
print('3 Multiplication\n')
print('4 Division\n')


choice = input('Enter a number (1/2/3/4)\n')

num1 = float(input("Enter Number 1:"))
num2 = float(input("Enter Number 2:"))

if choice == "1":
    print(num1, "+" , num2, "=", (num1+num2))

elif choice == "2":
    print(num1, "-" , num2, "=", (num1-num2))

elif choice == "3":
    print(num1, "*" , num2, "=", (num1*num2))

elif choice == "4":
       print(num1, "/" , num2, "=", (num1/num2))

    

