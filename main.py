# def get_choices():
#     #How to create an variable in python 
#     player_choice = input("enter a choice (rock, paper, scissors: )")
#     computer_choice = "paper"
# # how to create a function in python 
# # funciton is the set of code it runs when its called
# # how to put the varaibls in function
#     choices ={"player":player_choice,"computer":computer_choice}

#     return choices
# # def greeting():
# #     return "Hi"
# # response = greeting()
# # print(response)
# choices = get_choices()
# print(choices)

# #dictionarys in python 
# dict ={"name" : "beau", "color":choices}
import random


def get_choices():
    player_choice = input("enter a choice (rock, paper, scissors: )")
    options = ["rock", "paper",'scissor']
    computer_choice = random.choice(options)
    choices ={"player":player_choice,"computer":computer_choice}
    return choices

# choices = get_choices()
# print(choices)

# food = ["pizza", "carrots", "eggs"]
# dinner = random.choice(food)
def check_win(player, computer):
    print(f"You chose  {player } , computer chose  {computer}")
    if player == computer:
        return "It's a tie"
    elif player == "rock":
        if computer == "scissors":
            return "Rock Smashses scissors! you win"
        else:
           return "paper cover  rock! You lose."
    elif player == "paper":
        if computer == "rock":
            return "Paper covers rock! You lose"
        else:
            return "Scissors! cuts papers you lose."
        
choices = get_choices()
choices = {"Player": "rcok","computer":"paper"}
p_choice = choices["computer"]

result = check_win(choices["player"], choices["computer"])
print(result)


        
        
    # elif player == "rock" and  computer == 'scissors':
    #     return "Rock smashes scissors! You win!"
    # elif player == "rock" and computer == " paper":
    #     return "Paper covers rock! You lose."
return [player, computer]

age = 25 
print(f"jim is {age} yeers old.")

# a = 3
# b = 5
# if a == b:
#     print("yes")
# else:
#     print("Not")

check_win("rock", "paper")

age = 20 
if age >= 18:
    print("You are an adult")
elif age > 12:
    print("You are a teenager")
elif age > 1:
    print("You are a child")
else:
    print("You are a baby")





    