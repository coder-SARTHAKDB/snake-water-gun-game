import random


def username_change():
 history = input("Want to change username type yes or no:").strip().lower()
 with open("usernames.txt") as f:
  usernames=f.read()
  if(usernames == ""):
   You = input("Enter your username:")
   f=open("usernames.txt","w")
   f.write(You)
   f.close()
   
  else:
     while(history!="yes" and history!="no"):
      print("Enter valid statement,yes or no")
      history=input("you want to change username yes or no:")

     if(history=="no"):
      f=open("usernames.txt")
      You=f.read()
      f.close()

      print(f"Welcome back {usernames}")
     elif(history=="yes"):
         with open("usernames.txt","w") as f:
          You = input("Enter your new username:")
          f.write(You)
 return You


      
      
def show_choice():
 bot_choice= random.choice([1, 0, -1])
 your_choice= input("enter your choice:").strip().lower() #strip() removes leading and trailing whitespace,lower() converts the input to lowercase
 you_dict = {"snake":1 , "gun":0 , "water": -1}

 while your_choice not in you_dict:
    print("Invalid choice, please choose snake, gun or water")
    your_choice= input("enter your choice:")
 else:
    you_choosed = you_dict[your_choice]
    reverse_dict ={1:"snake" , 0:"gun" , -1: "water"}
    bot_choosed = reverse_dict[bot_choice]

    print(f"you choosed: {your_choice}\nBot choosed: {bot_choosed}  ")
    return you_choosed,bot_choice
 
    

def decide_winner(you_choosed , bot_choice, You):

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

You = username_change() 
you_choosed, bot_choice = show_choice()
decide_winner(you_choosed , bot_choice , You)


    



