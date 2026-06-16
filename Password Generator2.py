
import random
import string

print("=" * 50)
print("      PASSWORD GENERATOR")
print("=" * 50)

length = int(input("Enter Password Length: "))

print("\nSelect Password Complexity")
print("1. Letters Only")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Special Characters")

choice = input("Enter Choice (1-3): ")

if choice == "1":
    characters = string.ascii_letters

elif choice == "2":
    characters = string.ascii_letters + string.digits

elif choice == "3":
    characters = string.ascii_letters + string.digits + string.punctuation

else:
    print("Invalid Choice!")
    exit()

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print("=" * 50)
print(password)
print("=" * 50)