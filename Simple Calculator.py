
print("=" * 40)
print("       🧮 SMART CALCULATOR 🧮")
print("=" * 40)
num1 = float(input("Enter First Number  : "))
num2 = float(input("Enter Second Number : "))
print("\nChoose an Operation")
print("-" * 40)
print("1 ➜ Addition (+)")
print("2 ➜ Subtraction (-)")
print("3 ➜ Multiplication (*)")
print("4 ➜ Division (/)")
print("-" * 40)

choice = input("Enter Your Choice (1-4): ")

print("\n" + "=" * 40)

if choice == "1":
    result = num1 + num2
    print(f"✅ Addition Result       : {result}")

elif choice == "2":
    result = num1 - num2
    print(f"✅ Subtraction Result    : {result}")

elif choice == "3":
    result = num1 * num2
    print(f"✅ Multiplication Result : {result}")

elif choice == "4":
    if num2 != 0:
        result = num1 / num2
        print(f"✅ Division Result       : {result:.2f}")
    else:
        print("❌ Error: Division by Zero is not Allowed!")

else:
    print("❌ Invalid Choice! Please Select 1-4.")

print("=" * 40)
print("      Thank You for Using")
print("        SMART CALCULATOR")
print("=" * 40)