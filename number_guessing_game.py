import random

correct_num = random.randint(1, 10)
num = 0
while num != correct_num:
    try:
        num = int(input("Guess a number from 1-10: "))
        if num == correct_num:
            print("you guessed correct!!")
        else:
            print("keep guessing:)")
    except ValueError:
        print("Please enter a valid number!")