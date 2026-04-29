num1= int(input("First number: "))
num2= int(input("Second number: "))

print("1. Add")
print("2. Substract")

choice = input("Choose: ")

if choice == "1" :
    print(num1+num2)
elif choice == "2" :
    print(num1-num2)

else:
    print("Invalid choice")



