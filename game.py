import random

choices = ["stone", "paper", "scissor"]
user_score = 0
comp_score = 0

print("--- STONE PAPER SCISSOR ---")

while True:
    user = input("\nEnter choice (stone/paper/scissor) or 'q' to quit: ").lower().strip()
    
    if user == 'q':
        break
    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)
    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a DRAW!")
    elif (user == "stone" and computer == "scissor") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissor" and computer == "paper"):
        print("You WIN!")
        user_score += 1
    else:
        print("You LOSE!")
        comp_score += 1

    print(f"SCORE -> You: {user_score} | Computer: {comp_score}")

print(f"\nFinal Score: {user_score}-{comp_score}. See ya!")