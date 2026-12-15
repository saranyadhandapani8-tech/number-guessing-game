import random 
print("===== NUMBER GUESSING GAME =====")
print("-------------")
print("1. Easy level")
print("2. Medium level")
print("3. Hard level")
level = input("Choose your level: ")
if level == "1":
    number = random.randint(1, 10)
    attempts = 5
    print("Easy level selected!")

elif level == "2":
    number = random.randint(1, 50)
    attempts = 7
    print("Medium level selected!")

elif level == "3":
    number = random.randint(1, 100)
    attempts = 10
    print("Hard level selected!")

else:
    print("Invalid level!")
    number = None
if number is not None:

    print("\nGuess the number!")
while attempts > 0:
    guess = int(input("Enter your guess: "))
    if guess == number:
        print("Correct! You won!")
        break
    elif guess > number:
        print("Too high! Try again.")
    else:
        print("Too low! Try again.")
    attempts -= 1
    print("Attempts left:", attempts)
if attempts == 0:
    print("Game over! ")
    print("The number was:", number)

    print("Thanks for playing!") 





