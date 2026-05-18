                 # Dice Rolling game !



# import random

# while True:
#     reponse = input("Roll the dice ? (y/n): ").lower()
#     if reponse == 'y':
#         num1 = random.randint(1, 6)
#         num2 = random.randint(1, 6)
#         print(f"({num1}, {num2})")
#     elif reponse == 'n':
#         print ("Thanks for playing !")
#         break
#     else :
#         print("Invalid choice!")





                  # Number Guessing game !



# import random 

# reel_guess = random.randint(1, 100)
# while True:
#     try:
#         guess = int(input('Guess the number betweeen 1 and 100: '))
#         if guess > reel_guess :
#             print('Too High!')
#         elif guess < reel_guess :
#             print('Too Low!')
#         else :
#             print('Congratulations! You guessed the number.')
#             break
#     except ValueError:
#         print('Please enter a valid number')





                   # rock_paper_scissor game   






import random

dct = {
    'r':'🪨',
    'p':'📜',
    's':'🪚'
}
choices = ('r', 'p', 's')

while True:
    computer_choice = random.choice(choices) # Moved inside the loop
    human_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()
    
    if human_choice in choices:
        print(f'You chose {dct[human_choice]}')
        print(f'Computer chose {dct[computer_choice]}') # Added space
        
        if human_choice == computer_choice:
            print('Tie')
        elif ((human_choice == 'r' and computer_choice == 's') or 
              (human_choice == 'p' and computer_choice == 'r') or 
              (human_choice == 's' and computer_choice == 'p')):
            print('You win')
        else:
            print('You lose')
    else:
        print('Invalid choice!') # Corrected typo from "chose" to "choice"
        
    continuite = input('Continue? (y/n): ').lower()
    if continuite != 'y':
        break


