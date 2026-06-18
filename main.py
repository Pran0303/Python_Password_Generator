import random
import string

def generate_password(length, use_numbers, use_symbols):

    characters = string.ascii_letters

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


print("=================================")
print("     Python Password Generator")
print("=================================")

while True:

    try:

        length = int(input("\nEnter password length: "))

        if length < 6:
            print("Password must be at least 6 characters long.")
            continue

        numbers = input("Include numbers? (yes/no): ").lower()
        symbols = input("Include symbols? (yes/no): ").lower()

        use_numbers = numbers == "yes"
        use_symbols = symbols == "yes"

        password = generate_password(
            length,
            use_numbers,
            use_symbols
        )

        print("\nGenerated Password:")
        print(password)

        again = input(
            "\nGenerate another password? (yes/no): "
        ).lower()

        if again != "yes":
            print("\nGoodbye!")
            break

    except ValueError:
        print("Please enter a valid number.")