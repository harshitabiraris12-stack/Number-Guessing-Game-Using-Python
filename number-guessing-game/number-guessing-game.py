import random

print("===== Number Guessing Game =====")
print("1. Easy (1 - 10)")
print("2. Medium (1 - 50)")
print("3. Hard (1 - 100)")

choice = input("Choose Difficulty: ")

if choice == "1":
    secret_number = random.randint(1, 10)
    maximum = 10

elif choice == "2":
    secret_number = random.randint(1, 50)
    maximum = 50

else:
    secret_number = random.randint(1, 100)
    maximum = 100

attempts = 0

while True:

    guess = int(input(f"Guess the number (1-{maximum}): "))
    attempts += 1

    if guess < secret_number:
        print("Too Low!")

    elif guess > secret_number:
        print("Too High!")

    else:
        print(f"\nCongratulations! You guessed the number in {attempts} attempts.")
        break
