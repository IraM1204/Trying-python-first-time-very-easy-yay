import random

from art import logo
print(logo)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
           31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59,
           60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89,
           90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]

chosen_number = random.choice(numbers)

print("Im thinking of a number between 1 to 100!")

chooser = input("Choose a level - hard or easy (type 'hard' for the former and 'easy' for the latter): ").lower()

if chooser == 'easy':
    easy_chances = 10
    print(f"You have {easy_chances} guesses.")
    guessing_start = False
    while not guessing_start:
        user_chose = int(input("Make a guess: "))
        if user_chose != easy_chances:
            easy_chances -= 1
            if user_chose < chosen_number:
                print("Too low")
                print(f"You have {easy_chances} attempts remaining to guess the number")
                if easy_chances == 0:
                    print(f"You lose. The answer was {chosen_number}")
                    guessing_start = True
            elif chosen_number < user_chose:
                print("Too high")
                print(f"You have {easy_chances} attempts remaining to guess the number")
                if easy_chances == 0:
                    print(f"You lose. The answer was {chosen_number}")
                    guessing_start = True
            elif chosen_number == user_chose:
                print(f"You got it! The answer was {user_chose}")
                guessing_start = True

elif chooser == "hard":
    hard_chances = 5
    print(f"You have {hard_chances} guesses.")
    guessing_start = False
    while not guessing_start:
        user_chose = int(input("Make a guess: "))
        if user_chose != hard_chances:
            hard_chances -= 1
            if user_chose < chosen_number:
                print("Too low")
                print(f"You have {hard_chances} attempts remaining to guess the number")
                if hard_chances == 0:
                    print(f"You lose. The answer was {chosen_number}")
                    guessing_start = True
            elif chosen_number < user_chose:
                print("Too high")
                print(f"You have {hard_chances} attempts remaining to guess the number")
                if hard_chances == 0:
                    print(f"You lose. The answer was {chosen_number}")
                    guessing_start = True
            elif chosen_number == user_chose:
                print(f"You got it! The answer was {user_chose}")
                guessing_start = True