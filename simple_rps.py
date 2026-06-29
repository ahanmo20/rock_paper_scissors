import random 
while True: 
    choices = ["rock","paper","scissors"] 
    comp_choice = random.choice(choices) 
    play_choice = input("Enter your choice rock, paper, scissors or quit: ").lower().strip() 
    print(f"The program answer is {comp_choice}") 
    if play_choice not in choices: 
        if play_choice == "quit":     
            print("Ok thanks for playing")
            break
        else:
            print("Invalid choice. Please choose rock, paper, or scissors.") 
    elif play_choice == "rock": 
        if comp_choice == "rock": 
            print("It's a draw!") 
        elif comp_choice == "scissors": 
            print("You win!") 
        elif comp_choice == "paper": 
            print("You lose!") 
    elif play_choice == "paper": 
        if comp_choice == "paper": 
            print("It's a draw!") 
        elif comp_choice == "rock": 
            print("You win!") 
        elif comp_choice == "scissors": 
            print("You lose!") 
    elif play_choice == "scissors": 
        if comp_choice == "scissors": 
            print("It's a draw!") 
        elif comp_choice == "paper": 
            print("You win!") 
        elif comp_choice == "rock": 
            print("You lose!")