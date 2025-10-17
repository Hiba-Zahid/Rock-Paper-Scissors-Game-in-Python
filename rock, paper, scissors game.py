import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "win"
    else:
        return "lose"

def play_game():
    print("🎮 Welcome to Rock, Paper, Scissors!")
    print("Type 'rock', 'paper', or 'scissors'. Type 'exit' to quit early.")
    
    rounds = 100
    wins = 0
    losses = 0
    ties = 0

    for round_num in range(1, rounds + 1):
        print(f"\n🔁 Round {round_num} of {rounds}")
        user_choice = input("Your choice: ").strip().lower()

        if user_choice == "exit":
            print("👋 Game exited early.")
            break
        if user_choice not in ["rock", "paper", "scissors"]:
            print("❌ Invalid choice. Try again.")
            continue

        computer_choice = get_computer_choice()
        print(f"🤖 Computer chose: {computer_choice}")

        result = get_winner(user_choice, computer_choice)

        if result == "win":
            print("✅ You win!")
            wins += 1
        elif result == "lose":
            print("❌ You lose.")
            losses += 1
        else:
            print("➖ It's a tie.")
            ties += 1

        print(f"📊 Score: Wins={wins}, Losses={losses}, Ties={ties}")

    print("\n🏁 Game Over!")
    print(f"Final Score after {round_num} rounds: 🏆 Wins={wins}, ❌ Losses={losses}, ➖ Ties={ties}")

# Run the game
play_game()
