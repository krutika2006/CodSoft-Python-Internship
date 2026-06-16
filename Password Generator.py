
import random
import string

print("=" * 45)
print("      PASSWORD GENERATOR")
print("=" * 45)

letters = int(input("Enter number of letters: "))
numbers = int(input("Enter number of digits: "))
symbols = int(input("Enter number of special characters: "))

password = []

for i in range(letters):
    password.append(random.choice(string.ascii_letters))

for i in range(numbers):
    password.append(random.choice(string.digits))

for i in range(symbols):
    password.append(random.choice(string.punctuation))

random.shuffle(password)

final_password = "".join(password)

print("\nGenerated Password")
print("-" * 45)
print(final_password)
print("-" * 45)

print("\nPassword Length:", len(final_password))
print("Password Generated Successfully!")