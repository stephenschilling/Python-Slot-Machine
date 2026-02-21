#Python Slot Machine
import random

def spin_row():
    symbols = ["🍒", "🍉", "🍋", "🔔", "⭐"]
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print("******************************")
    print(" | ".join(row))
    print("******************************")

def pay_out(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 5
        elif row[0] == "🍉":
            return bet * 10
        elif row[0] == "🍋":
            return bet * 15
        elif row[0] == "🔔":
            return bet * 20
        elif row[0] == "⭐":
            return bet * 25
    elif row[0] == row[1] or row[1] == row[2] or row[0] == row[2]:
        return bet * 2
    else:
        return 0

def main():
    balance = 100
    print("******************************")
    print("Welcome to the Python Slot Machine!")
    print("Symboles: 🍒 🍉 🍋 🔔 ⭐")
    print("******************************")

    while balance > 0:
        print(f"Your current balance is: ${balance}")
        input("Place your bet amount: ")

        if not bet.isdigit() or int(bet) <= 0:
            print("Invalid bet amount. Please enter a positive number.")
            continue

        bet = int(bet)
        if bet > balance:
            print("You cannot bet more than your current balance.")
            continue

        if bet <= 0:
            print("Bet amount must be greater than zero.")
            continue

        balance -= bet
        row = spin_row()
        print("Spinning... ", end="")
        print_row(row)
        payout = pay_out(row, bet)
       
        if payout > 0:
            print(f"Congratulations! You won ${payout}!")
        else:
            print("Sorry, you lost this round.")
        balance += payout

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thank you for playing! Goodbye!")
            break

    print("******************************")
    print("Game over! Your final balance is: ${balance}")
    print("******************************")
    
if __name__ == "__main__":
    main()