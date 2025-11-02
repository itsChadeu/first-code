import random

def_ play_game():
    print ("🎯 Welcome to the Number Guessing Game!")

    # Let the player pick difficulty
    while True:
        level = input ("CHoose a difficulty (easy, medium, hard): ").lower()
        if level == "easy":
            max_num = 10
            max_tries = 6
            break
        elif level == "medium":
            max_num = 20
            max_tries = 5
            break
        elif level == "hard":
            max_num = 50
            max_tries = 4
            break
        else:
            print ("Please type easy, medium, or hard.")

        secret = random.randint(1, max_num)
        tries = 0

        print (f"I'm thinking of a number between 1 and {max_num}. You have {max_tries} tries!")

        while tries < max_tries:
            guess = input ("Take a guess: ")

            if not guess.isdigit ():
                print ("Please enter a number.")
                continue
                
                guess = int(guess)
                tries += 1

                if guess < secret:
                    print ("Too low!")
                elif guess > secret:
                    print ("Too high!")
                else:
                    print ("🎉 You got it in {tries} tries!")
                    break

            else:
                print (f"💀 Out of tries! The number was {secret}. ")
            
        def main():
            while True:
                play_game()
                again = input ("Play again? (y/n): ").lower()
                if again != "y":
                    print ("Thanks for playing! 👋")
                    break

        if __name__ == "__main__":
            main ()
            


    