import random

a = random.randint(1, 100)
c = 0

while True:
    n = int(input("Guess a number (1-100): "))
    c += 1

    if n < a:
        print("higher")
    elif n > a:
        print("lower")
    else:
        print("Congratulations! You guessed the number in", c, "tries.")
        break