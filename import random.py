import random

number = random.randint(1,100)

while True:

    #variables in use
    guess = input("what is the number I'm thinking of? between 1 and 100")
    try:
        guess = int(guess)
    except ValueError:
        print("please enter a valid number between 1 and 100")
        continue
    # loops
    if guess < 1 or guess > 100:
        print("please enter a valid number between 1 and 100")
        continue

    if guess == number:
        print("well done, you have guessed the correct number")
        break

    if guess > number:
        print("too high, please try again")
        continue

    if guess < number:
        print("too low, please try again")
        continue
    
