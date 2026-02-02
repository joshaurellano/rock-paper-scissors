#rock-paper-scissor game

import os
import platform
import random

def clear_screen ():
    if(platform.system() == 'Windows'):
        os.system('cls')
    else:
        os.system('clear')
    
input_choice = ['Rock', 'Paper', 'Scissor']
# For single player mode

def single_player():

    mode_on = True

    clear_screen()

    while mode_on:

        clear_screen()

        player_input = input("Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")
        
        if player_input not in ['1', '2', '3']:
            
            continue
            print('Invalid choice. Try again')

        player_input_choice = input_choice[int(player_input) - 1]
        print(f'You choose {player_input_choice}')

        

        print('Computers turn...')
        comp_choice = random.randint(1, 3)
        comp_input_choice = input_choice[int(comp_choice) - 1]
        print(f'Computer chooses: {comp_input_choice}')

        if int(player_input) == 1 and comp_choice == 3:
            print('You Win')
        elif int(player_input) == 2 and comp_choice == 1:
            print('You Win')
        elif int(player_input) == 3 and comp_choice == 2:
            print('You Win')
        elif int(player_input) == comp_choice:
            print('Its a draw')
        else:
            print('Sorry you lose')

        play_again = input('Do you want to play again [Y/n] ?: ')
        if play_again.lower() == 'n':
            break
       

# For 2 player mode 

def two_player():
    
    clear_screen()

    mode_on = True

    while mode_on:

        
        player1_input = input("Player 1, enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")
        
        if(player1_input not in ['1', '2', '3']):
            print('Invalid selection. Try again')
            continue
            
        print('Player 1 has selected')


        player2_input = input("Player 2, enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")
        
        if(player2_input not in ['1', '2', '3']):
            print('Invalid selection. Try again')
            continue
        
        print('Player 2 has selected')


        print(f'Player 1 chooses {input_choice[int(player1_input) - 1]}')
        print(f'Player 2 chooses {input_choice[int(player2_input) - 1]}')

        if(int(player1_input) == 1 and int(player2_input) == 3 ):
            print('Player 1 wins')
        elif (int(player1_input) == 2 and int(player2_input) == 1 ):
            print('Player 1 wins')
        elif (int(player1_input) == 3 and int(player2_input) == 2 ):
            print('Player 1 wins')
        elif(int(player1_input) == int(player2_input)):
            print('Draw')
        else:
            print('Player 2 wins')

        play_again = input('Do you want to play again [Y/n] ?: ')
        if play_again.lower() == 'n':
            break

# Home Screen

is_running = True

while is_running:

    clear_screen()

    print('START NEW GAME')
    print('[1] 1 V Computer mode')
    print('[2] 1 V 1 mode')
    print('[3] QUIT')

    choice = input()

    if choice == '1':
        single_player()
    elif choice == '2':
        two_player()
    elif choice == '3':
        is_running = False
    else:
        print('Incorrect choice. Try again')
