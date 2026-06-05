import random

bot_choice= random.choice([1, 0, -1])
with open("usernames.txt") as f:
  usernames=f.read()
  if(usernames == ""):
    You = input("Enter your username:")
    f=open("usernames.txt","w")
    f.write(You)
    f.close


  else:
    print(f"Welcome back {usernames}")


your_choice= input("enter your choice:")
you_dict = {"snake":1 , "gun":0 , "water": -1}

if your_choice not in you_dict:
    print("Invalid choice, please choose snake, gun or water")
else:
    you_choosed = you_dict[your_choice]
    reverse_dict ={1:"snake" , 0:"gun" , -1: "water"}
    bot_choosed = reverse_dict[bot_choice]

    print(f"you choosed: {your_choice}\nBot choosed: {bot_choosed}  ")

    if(you_choosed == 1 and bot_choice== -1):
     print(f"{You} won ")

    elif(you_choosed == 0 and bot_choice== 1):
     print(f"{You} won ")

    elif(you_choosed == -1 and bot_choice== 0):
     print(f"{You} won ")

    elif(you_choosed == bot_choice):
     print("Tie, play again")

    else:
     print("Bot won ,Better luck next time!")



