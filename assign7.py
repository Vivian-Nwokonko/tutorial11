#ASSIGNMENT

#1.use python to write a code for users to play rock, paper and scissors against the computer

#how the game is played:
#Winning rules
#"rock vs paper -- paper wins
# rock vs scissors -- rock wins
#paper vs scissors -- scissors wins



import random

# Function to get the computer's choice
def compChoice():
    option = ['rock', 'paper', 'scissors']
    return random.choice(option)
computer_choice = compChoice()


# Function to get the player's choice
def playerChoice():
    choice = input("Enter rock, paper, or scissors: ").lower()
    while choice not in ['rock', 'paper', 'scissors']:
        choice = input("Invalid input. Please enter rock, paper, or scissors: ").lower()
    return choice
player_choice = playerChoice()

# Function to determine the winner
def getWinner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'scissors' and computer == 'paper') or \
         (player == 'paper' and computer == 'rock'):
        return "You win!"
    else:
        return "Computer wins!"

# Main function to run the game
def gameTime():
    print(f"Welcome to Rock, Paper, Scissors!")
    
    

    print(f"\nYou chose: {player_choice}")
    print(f"Computer chose: {computer_choice}")
    
    result = getWinner(player_choice, computer_choice)
    print(f'{result}')

# Run the game
gameTime()


#place words in a dictionary and then fill in the missing