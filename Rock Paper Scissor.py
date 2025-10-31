import random

def get_computer_choice():
    """Randomly selects the computer's choice."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def get_user_choice():
    """Gets the user's choice and validates the input."""
    while True:
        # Prompt user and convert input to lowercase for case-insensitive comparison
        user_input = input("Enter your choice (rock, paper, scissors) or 'q' to quit: ").lower()

        if user_input == 'q':
            return 'q'
        elif user_input in ['rock', 'paper', 'scissors']:
            return user_input
        else:
            print("Invalid input. Please enter 'rock', 'paper', or 'scissors'.")

def determine_winner(user_choice, computer_choice):
    """Determines the winner of the round."""
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        return "You win!"
    else:
        return "Computer wins!"

def play_game():
    """The main function to run the game loop."""
    print("Welcome to Rock, Paper, Scissors!")

    user_score = 0
    computer_score = 0

    while True:
        # Get choices
        user_choice = get_user_choice()

        # Check for quit
        if user_choice == 'q':
            print("\nThanks for playing! Final Score:")
            print(f"You: {user_score} | Computer: {computer_score}")
            # Determine overall winner for the final message
            if user_score > computer_score:
                print("😈 You are the overall champion! 😈")
            elif user_score < computer_score:
                print("👿 The computer is the overall champion! 👿")
            else:
                print("It's an overall tie! Well played. 🤝")
            break

        computer_choice = get_computer_choice()

        # Display choices
        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        # Determine and display winner
        result = determine_winner(user_choice, computer_choice)
        print(f"\nResult: {result}")

        # Update scores
        if result == "You win!":
            user_score += 1
        elif result == "Computer wins!":
            computer_score += 1

        # Display current score
        print(f"Current Score -> You: {user_score} | Computer: {computer_score}\n")
        print("-" * 30) # Separator for next round

# Start Game
if __name__ == "__main__":
    play_game()