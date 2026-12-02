# calculator program

num1 = float(input(" Enter the first number:"))
num2 = float(input(" Enter the second number:"))

print("1.Addition (+)")
print("2.Subtract(-)")
print("3.Multiplication(*)")
print("4.Division(/)")

choice = input(" Enter your choice(1/2/3/4):")

if choice == "1":
    print("Addition=", num1 + num2)
    
elif choice == "2":
    print("Subtarct=", num1 - num2)
    
elif choice == "3":
    print("Multiplication=", num1 * num2)
    
elif choice == "4":
    if num2!=0:
       print("Divistion=", num1 / num2)
       
    else:
        print("0 se divide nahi kar sakte")
else:
        print("Invalid choice")
    