import random
import os


def clear_screen():
    """Clear the screen for better user experience."""
    os.system('cls' if os.name == 'nt' else 'clear')


def display_rules():
    """Display the game rules."""
    print("\n" + "=" * 50)
    print(" ROCK-PAPER-SCISSORS GAME! ")
    print("=" * 50)
    print("Rules:")
    print("• Rock beats Scissors")
    print("• Scissors beats Paper")
    print("• Paper beats Rock")
    print("=" * 50 + "\n")


def get_user_choice():
    """Get and validate user's choice."""
    while True:
        print("\nChoose your move:")
        print("1. Rock ")
        print("2. Paper ")
        print("3. Scissors ")
        print("4. Quit ")
        choice = input("\nEnter your choice (1-4): ").strip().lower()
        if choice in ['1', 'rock', 'r']:
            return 'rock'
        elif choice in ['2', 'paper', 'p']:
            return 'paper'
        elif choice in ['3', 'scissors', 's']:
            return 'scissors'
        elif choice in ['4', 'quit', 'q']:
            return 'quit'
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")


def get_computer_choice():
    """Generate computer's random choice."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)


def determine_winner(user_choice, computer_choice):
    """Determine the winner of the round."""
    if user_choice == computer_choice:
        return 'tie'
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
            (user_choice == 'scissors' and computer_choice == 'paper') or \
            (user_choice == 'paper' and computer_choice == 'rock'):
        return 'user'
    else:
        return 'computer'


def display_round_result(user_choice, computer_choice, winner):
    """Display the result of the current round."""
    print(f"\n Your choice: {user_choice.title()} ️")
    print(f"Computer choice: {computer_choice.title()}️")
    print("-" * 40)
    if winner == 'user':
        print("YOU WIN this round!")
    elif winner == 'computer':
        print("Computer wins this round!")
    else:
        print(" !!It's a TIE!!")


def display_scores(user_score, computer_score):
    """Display current scores."""
    print(f"\n SCORES:")
    print(f"   You: {user_score} | Computer: {computer_score}")


def play_again():
    """Ask user if they want to play another round."""
    while True:
        play = input("\nPlay again? (y/n): ").strip().lower()
        if play in ['y', 'yes']:
            return True
        elif play in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")


def main():
    """Main game loop."""
    clear_screen()
    display_rules()

    user_score = 0
    computer_score = 0
    rounds = 0
    print("Let's play! Type 'quit' or '4' anytime to exit.\n")
    while True:
        rounds += 1
        print(f"\n--- ROUND {rounds} ---")
        user_choice = get_user_choice()
        if user_choice == 'quit':
            break
        computer_choice = get_computer_choice()
        winner = determine_winner(user_choice, computer_choice)
        display_round_result(user_choice, computer_choice, winner)
        if winner == 'user':
            user_score += 1
        elif winner == 'computer':
            computer_score += 1
        display_scores(user_score, computer_score)
        if not play_again():
            break
    clear_screen()
    print("\n" + "=" * 50)
    print(" GAME OVER! ")
    print("=" * 50)
    print(f"Final Score - You: {user_score} | Computer: {computer_score}")
    print(f"Total Rounds Played: {rounds}")
    if user_score > computer_score:
        print("\n CONGRATULATIONS! You won the game! ")
    elif computer_score > user_score:
        print("\n Better luck next time! The computer won.")
    else:
        print("\n It was a perfect tie!")
    print("=" * 50)


if __name__ == "__main__":
    main()
