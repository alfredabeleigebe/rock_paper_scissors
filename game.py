import random
num = 0
win = 0
answer = input("Do you want to play Rock Paper Scissors? (yes/no): ").lower()
while True:
    if answer == "yes":
        while num < 3:
            options = ("Rock", "Paper", "Scissors")
            bot_pick = random.choice(options)
            user = input("Rock Paper Scissors shoot: ").lower()
            if user == "rock" and bot_pick == "Rock":
                print(bot_pick)
                print("That round was a draw")
                num += 1
                win += 0
            elif user == "rock" and bot_pick == "Paper":
                print(bot_pick)
                print("haha you lose!")
                num += 1
                win -= 1
            elif user == "rock" and bot_pick == "Scissors":
                print(bot_pick)
                print(" You won? c'mon lets go again")
                num += 1
                win += 1
            elif user == "paper" and bot_pick == "Paper":
                print(bot_pick)
                print("That round was a draw")
                num += 1
                win += 0
            elif user == "paper" and bot_pick == "Rock":
                print(bot_pick)
                print(" You won? c'mon lets go again")
                num += 1
                win += 1
            elif user == "paper" and bot_pick == "Scissors":
                print(bot_pick)
                print("haha you lose!")
                num += 1
                win -= 1
            elif user == "scissors" and bot_pick == "Scissors":
                print(bot_pick)
                print("That round was a draw")
                num += 1
                win += 0
            elif user == "scissors" and bot_pick == "Paper":
                print(bot_pick)
                print(" You won?    c'mon lets go again")
                num += 1
                win += 1
            elif user == "scissors" and bot_pick == "Rock":
                print(bot_pick)
                print("haha you lose!")
                num += 1
                win -= 1
        if win > 0:
            print("You win the game!")
        elif win < 0:
            print("You lose the game!")
        else:
            print("The game is a draw!")
        data = input("Wanna play again? (yes/no): ").lower()
        if data == "yes":
            num = 0
            win = 0
            continue
        elif data == "no":
            print("Okay, maybe next time!")
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")
    elif answer == "no":
        print("Okay, maybe next time!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
        break



