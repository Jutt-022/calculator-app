#simple calculator
print("1. Add")
print("2. Minus")
print("3. Multiply")
print("4. Divide")

choice = input("(1-4): ")
a = float(input("Doosra number"))
b = float(input("Doosra number"))

if choice == "1":
    print("jawab hai:", a+b)
elif choice =="2":
    print("jawab hai:",a-b)
elif choice =="3":
    print("jawab hai:",a*b)
elif choice == "4":
    print("jawab hai:",a/b)
else:
    print("Ghalat number!")
