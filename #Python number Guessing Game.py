#Python number Guessing Game
import random
low_number = 0
high_number = 100
answer = random.randint(low_number, high_number)
guesses = 0
is_running = True

print("Python Number Guessing Game!")
print(f"Select a Number Between {low_number} and {high_number}")

while is_running:
    guess = input("Enter Your Guess: ")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1

        if guess < low_number or guess > high_number:
            print("The Number Is Not In The Range!")
            print(f"Select a Number Between {low_number} and {high_number}")
        elif guess < answer:
            print("Too Low! Try Again!")
        elif guess > answer:
            print("Too High! Try Again!")
        else:
            print(f"Correct! The answer was {answer}")
            print(f"Number of Guesses: {guesses}")        
            is_running = False


    else:
        print("Invalid Guess")
        print(f"Select a Number Between {low_number} and {high_number}")

        
