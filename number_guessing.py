
import random

def number_guessing_game():
    print("================================")
    print("     NUMBER GUESSING GAME")
    print("================================")

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0

        print("\nI have selected a number between 1 and 100.")

        while True:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1

                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100.")

                elif guess < secret_number:
                    print("Too low! Try again.")

                elif guess > secret_number:
                    print("Too high! Try again.")

                else:
                    print("\nCongratulations! You guessed correctly!")
                    print("Correct Number:", secret_number)
                    print("Number of attempts:", attempts)

                    # Grading System
                    if attempts <= 3:
                        grade = "A"
                        performance = "Excellent"

                    elif attempts <= 6:
                        grade = "B"
                        performance = "Very Good"

                    elif attempts <= 10:
                        grade = "C"
                        performance = "Good"

                    else:
                        grade = "D"
                        performance = "Poor"

                    print("\n========== YOUR RESULT ==========")
                    print("Grade:", grade)
                    print("Performance:", performance)
                    print("=================================")

                    break

            except ValueError:
                print("Invalid input! Please enter a number.")

        play_again = input("\nDo you want to play again? (yes/no): ")

        if play_again.lower() != "yes":
            print("\nThank you for playing!")
            break


number_guessing_game()
