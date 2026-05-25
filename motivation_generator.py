import random

quotes = [
    "Small progress is still progress.",
    "Study now so future you will thank you.",
    "Discipline beats motivation.",
    "Every expert was once a beginner.",
    "One hour of studying is better than zero.",
    "Your future is created by what you do today.",
    "Don't give up just because it's hard."
]

print("=== Study Motivation Generator ===")

while True:
    print("\n1. Get Motivation")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\n" + random.choice(quotes))

    elif choice == "2":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
