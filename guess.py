import random
def main ():
    print ("🎯 Welcome to the Number Guessing Game!")
    print ("I'm thinking of a number between 1 and 20.")
    
    secret = random.randint(1, 20)
    tries = 0

    while True:
        guess = input ("Take a guess: ")

        # Check if user entered a number
        if not guess.isdigit ():
            print ("Please enter a number.")
            continue

        guess = int(guess)
        tries += 1

        if guess < secret:
            print ("Too low! Try again.")
        elif guess > secret:
            print ("Too high! Try again.")
        else:
            print (f"🎉 You got it in {tries} tries!")
            break

if __name__ == "__main__":
    main()