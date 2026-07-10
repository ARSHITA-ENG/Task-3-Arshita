import random

print("=" * 45)
print("      SMART PASSWORD GENERATOR")
print("=" * 45)

while True:

    name = input("\nEnter your name: ")
    favorite = input("Enter your favorite word: ")
    lucky = input("Enter your lucky number: ")

    print("\nChoose Password Style")
    print("1. Happy 😊")
    print("2. Gamer 🎮")
    print("3. Hacker 💻")

    choice = input("Enter choice (1-3): ")

    symbols = ["@", "#", "$", "&", "*", "!"]
    symbol = random.choice(symbols)
    number = str(random.randint(10, 99))

    if choice == "1":
        password = name.capitalize() + favorite.capitalize() + number + symbol

    elif choice == "2":
        password = favorite.upper() + "_" + lucky + symbol + number

    elif choice == "3":
        password = name[:2].upper() + favorite[:3].lower() + symbol + lucky + number

    else:
        print("Invalid Choice!")
        continue

    print("\nYour Password is:", password)

    # Password Strength
    if len(password) >= 12:
        print("Strength: Strong 💪")
    else:
        print("Strength: Medium 👍")

    again = input("\nGenerate another password? (yes/no): ")

    if again.lower() != "yes":
        print("\nThank you for using Smart Password Generator!")
        break