# RPS Build Challenge
# Team members:
# Date: 09/24/2026
#
# Fill in each section below in order. The comments tell you WHAT
# goes there and WHICH requirment it covers -- now HOW to write it.
# Use the Hint Wall if you get stuck on any one piece.

#
import random

beats = {"rock" : "scissors", "paper" : "rock", "scissors" : "paper"}



wins = 0
losses = 0
ties = 0 

playing = True
while playing:
    player_choice = input("Enter your choice (rock, paper or scissors) : ")
    computer_choice = random.choice(["rock", "paper", "scissors"])
    print(f"You chose {player_choice}.")
    print(f"Computer chose {computer_choice}.")

    if beats[player_choice] == computer_choice:
        print("You win")
        wins += 1
    elif beats[computer_choice] == player_choice:
        print("Computer wins")
        losses += 1
    else:
        print("It's a tie!")
        ties += 1

    again = input("Play again? (Y/N): ").upper()
    if again != "Y":
        playing = False

print(f"Final scores -- Wins: {wins}, Losses: {losses}, Ties: {ties}")