import random

choices = ["rock", "paper", "scissors"]
computer_choice = random.choice(choices)
player_choice = input("Enter your choice rock, paper, scissors: ").lower().strip()
if player_choice == "rock":
    if computer_choice == "rock":
        print("It's a tie! Both chose rock.")
    elif computer_choice == "paper":
        print("You lose! Paper beats rock.")
    else:
        print("You win! Rock beats scissors.")
elif player_choice == "paper":
    if computer_choice == "rock":
        print("You win! Paper beats rock.")
    elif computer_choice == "paper":
        print("It's a tie! Both chose paper.")
    else:
        print("You lose! Scissors beats paper.")
elif player_choice == "scissors":
    if computer_choice == "rock":
        print("You lose! Rock beats scissors.")
    elif computer_choice == "paper":
        print("You win! Scissors beats paper.")
    else:
        print("It's a tie! Both chose scissors.")
else:
    print("Invalid choice. Please choose rock, paper, or scissors.")
