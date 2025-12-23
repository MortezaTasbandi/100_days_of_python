''' This is Rock, Paper, and Scissors Game. In following please choose an item and type:
For Rock: 0
For Paper: 1
For Scissors: 2 
'''
import random

your_choice = input("What do you choose? Type the number: ")
rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""" 
paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game_images = [rock, paper, scissors]
computer_choice = random.choice(["0", "1", "2"])


if your_choice == "0" and computer_choice == "1":
    print(f"Your choice: {game_images[0]}")
    print(f"The computer choice: {game_images[1]}")
    print("Computer Won!")
elif your_choice == "0" and computer_choice == "2":
    print(f"Your choice: {game_images[0]}")
    print(f"The computer choice: {game_images[2]}")
    print("You Won!")
elif your_choice == "1" and computer_choice == "0":
    print(f"Your choice: {game_images[1]}")
    print(f"The computer choice: {game_images[0]}")
    print("You Won!")
elif your_choice == "1" and computer_choice == "2":
    print(f"Your choice: {game_images[1]}")
    print(f"The computer choice: {game_images[2]}")
    print("Comuter Won!")
elif your_choice == "2" and computer_choice == "0":
    print(f"Your choice: {game_images[2]}")
    print(f"The computer choice: {game_images[0]}")
    print("Comuter Won!")
elif your_choice == "2" and computer_choice == "1":
    print(f"Your choice: {game_images[2]}")
    print(f"The computer choice: {game_images[1]}")
    print("You Won!")
elif your_choice not in ["0", "1", "2"]:
    print("You typed wrong! Please try again!")
else:
    print(f"Your choice: {game_images[int(your_choice)]}")
    print(f"The computer choice: {game_images[int(computer_choice)]}")
    print("Draw! Play Again!")
 
    
    

