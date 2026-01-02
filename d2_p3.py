import random

count=0
def guess(number, guess_n):

    global count
    if(number==guess_n):
        count=count+1
        print("You Guessed it correct!")

    elif(number<guess_n):
        count=count+1
        print("Guess higher number")
        number=int(input("Enter number again: "))
        guess(number, guess_n)

    else:
        count=count+1
        print("Guess lower number")
        number=int(input("Enter number again: "))
        guess(number, guess_n)

guess_n= random.randint(1,100)
number=int(input("Enter number of your choice: "))
guess(number, guess_n)


