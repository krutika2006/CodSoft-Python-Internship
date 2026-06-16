

import random

user_score = 0
computer_score = 0

print("=" * 50)
print("        ROCK PAPER SCISSORS GAME")
print("=" * 50)

while True:

    print("\nChoose an option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        user_choice = "Rock"
    elif choice == "2":
        user_choice = "Paper"
    elif choice == "3":
        user_choice = "Scissors"
    else:
        print("Invalid Choice! Please try again.")
        continue

    computer_choice = random.choice(["Rock", "Paper", "Scissors"])

    print("\nYour Choice     :", user_choice)
    print("Computer Choice :", computer_choice)

    # Game Logic
    if user_choice == computer_choice:
        print("\nResult : It's a Tie!")

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        print("\nResult : You Win!")
        user_score += 1

    else:
        print("\nResult : Computer Wins!")
        computer_score += 1

    # Display Scores
    print("\nCurrent Score")
    print("-" * 25)
    print("You      :", user_score)
    print("Computer :", computer_score)

    # Play Again
    play_again = input("\nDo you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        break

print("\n" + "=" * 50)
print("              FINAL SCORE")
print("=" * 50)
print("You      :", user_score)
print("Computer :", computer_score)

if user_score > computer_score:
    print("\nCongratulations! You Won the Game.")
elif computer_score > user_score:
    print("\nComputer Won the Game.")
else:
    print("\nThe Game Ended in a Tie.")

print("\nThank You for Playing!")