from os import times

secret = 7
attempts = 0

while attempts < 5:
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct guess!")
        attempts += 1
        break
    elif guess < secret:
        print("Too low!")
        attempts += 1
    elif guess > secret:
        print("Too high!")
        attempts += 1
    else:
        print("Invalid guess")

if guess == secret :
    print("You guessed it in " , attempts , "attempts")
else:
    print("Sorry , You attempted ", attempts, "attempts")