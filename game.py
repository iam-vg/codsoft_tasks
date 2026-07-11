import random

def game():
    choices=["rock","paper","scissors"]
    print("----WELCOME TO THE GAME----")

    while True:
        pchoice=input("Enter your choice[rock, paper, scissors, or quit]=")

        if pchoice=="quit":
            print("---THANK U FOR PLAYING---")
            break
        if pchoice not in choices:
            print("invalid choice, try again\n")
            continue

        cchoice="".join(random.choices(choices))
        print("Opponents choice is=", cchoice)
        if pchoice==cchoice:
            print("tie\n")
            
        elif (pchoice == "rock" and cchoice == "scissors") or \
            (pchoice == "paper" and cchoice == "rock") or \
            (pchoice == "scissors" and cchoice == "paper"):
            print("You win this round!\n")
        
        else:
            print("Computer wins this round!\n")

if __name__=="__main__":
    game()
        

