import random
num = random.randint(1, 100)
previous = None
count = 1
replay = True
while replay:
    print("Guess the number")
    guess = int(input())
    while guess != num:
        if guess < 1 or guess > 100:
            print("OUT OF BOUNDS")
            print("Try again: ")
            guess = int(input())
            continue
        if previous == None:
            if abs(guess - num) <=10:
                print("Warm")
            else:
                print("Cold")
            print("Try again: " )
        elif (abs(guess - num) < abs(previous - num) ):
            print("Warmer")
            print("Try again: " )
        else:
            print("Colder")
            print("Try again: ")
        count+=1
        previous = guess
        guess = int(input())
    print("You guessed the number, the number is " + str(num))
    print(f"It took you {count} tries")
    count = 1
    previous = None
    num = random.randint(1, 100)
    print("Would you like to play again? (Y,N)")
    answer = input()

    while True:
        answer = answer.upper()
        if(answer == "Y"):
            break
        elif(answer == "N"):
            print("Goodbye")
            replay = False
            break
        else:
            print("Please enter Y or N")
            answer = input()

