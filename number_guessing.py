import random

def number_guessing_game():

    print("====================================")
    print("       NUMBER GUESSING GAME")
    print("====================================")

    while True:

        # Get range from user
        while True:
            try:
                lower = int(input("\nEnter the starting range: "))
                upper = int(input("Enter the ending range: "))

                if upper - lower <= 50:
                    print("Range must be greater than 50!")
                    print("Please enter the range again.")

                elif lower >= upper:
                    print("Ending range must be greater than starting range.")

                else:
                    break

            except ValueError:
                print("Invalid input! Enter numbers only.")

        # Generate random number
        secret_number = random.randint(lower, upper)

        print("\nI have selected a number between", lower, "and", upper)
        print("You have only 3 chances to guess the number!")

        attempts = 0
        guessed = False

        # Allow only 3 attempts
        while attempts < 3:

            try:
                guess = int(input("\nEnter your guess: "))
                attempts += 1

                if guess < lower or guess > upper:
                    print("Please guess within the given range.")
                    print("Chances used:", attempts, "/ 3")

                elif guess < secret_number:
                    print("Too low! Try a higher number.")
                    print("Chances remaining:", 3 - attempts)

                elif guess > secret_number:
                    print("Too high! Try a lower number.")
                    print("Chances remaining:", 3 - attempts)

                else:
                    print("\nCongratulations! You guessed correctly!")
                    print("Number of attempts:", attempts)
                    guessed = True
                    break

            except ValueError:
                print("Invalid input! Please enter a number.")
                attempts += 1
                print("Chances remaining:", 3 - attempts)

        # Display result
        if not guessed:
            print("\nSorry! You have used all 3 chances.")
            print("The correct number was:", secret_number)

        # Play again
        play_again = input("\nDo you want to play again? (yes/no): ")

        if play_again.lower() != "yes":
            print("\nThank you for playing!")
            print("====================================")
            break


number_guessing_game()