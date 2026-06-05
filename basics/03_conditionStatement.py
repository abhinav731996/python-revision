# if/else-------------------------------------------------------------------------
num1 = int(input("Enter 1st no."))
num2 = int(input("Enter 2nd no."))

print("press a form sum")
print("press b for subtract")

choice = input("Please select any option: ")

if choice == "a" and choice.lower():
    print("sum", num1 - num2)
elif choice == "b" and choice.lower():
    print("subtract", num1 - num2)
else:
    print('please select a valid option only "a" or "b"')