import random

def play(player, computer):
    if player == computer:
        return "tie"
    elif (player == "snake" and computer == "water") or \
         (player == "water" and computer == "gun") or \
         (player == "gun" and computer == "snake"):
        return "player"
    else:
        return "computer"

count = 0
a = int(input("Enter the number of times to play: "))

for i in range(a):
    choices = ["snake", "water", "gun"]
    computer = random.choice(choices)
    
    print("Enter your choice: snake=1, water=2, gun=3")
    player1 = int(input())
    
    if player1 == 1:
        player = "snake"
    elif player1 == 2:
        player = "water"
    elif player1 == 3:
        player = "gun"
    else:
        print("Invalid input! Try again.")
        continue  # repeat this round if input is invalid

    result = play(player, computer)
    
    print(f"Computer chose: {computer}")
    
    if result == "tie":
        print("Match is tied!")
    elif result == "player":
        print("WOW! You Won The Match")
        count += 1
    else:
        print("Sorry, You lost the match")

print(f"Your score is {count} out of {a}")
