import random
print("===== NUMBER GUESSING GAME =====")
print(" Easy level")
print("Guess a number between 1 and 20")
secret_number = random.randint(1, 20)
attempts =0
max_attempts = 6
while attempts < max_attempts:
    guess = int(input("Enter your number: "))
    attempts += 1
    if guess < secret_number:
        print("Too low! Try again"  )
    elif guess > secret_number:
        print("Too high! Try again"  )
    else:
        print("correct answer!")
        print("You won the game!")
        print("Attempts:", attempts)
        break
    print("Attempts left:", max_attempts - attempts)
else:
    print("Game Over !")
    print("secret number was:", secret_number)
    