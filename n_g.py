import random
a=input("Welcome to number Guessing project!\n"
      "I am thinking of a number between 1 and 10\n"
      "Choose a difficulty.Type 'easy' or 'hard': ")
if a=="easy":
    ng=10;
elif a=="hard":
    ng=5;
else:
    print("Follow the instructions properly")

num=random.randrange(1,100)
for i in range(ng,0,-1):
    print(f"You have {i} attempts left")
    make_guess = int(input("Make a guess:"))
    if make_guess > num:
        print("Too high!")
    else:
        print("Too low!")
    if i==1:
        print("Better luck next time!")
    else:
        print("Guess again!")





