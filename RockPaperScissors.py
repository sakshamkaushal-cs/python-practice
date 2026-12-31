import time
import random

list = ["rock","paper","scissors"]
U,C = 0,0 #Points
x,y,t = "User wins","Computer wins",0

def s(o):
    time.sleep(o)

def Cond(a,b) : #Different Conditions
   global U,C
   if a == b : #Tie Condition
       s(0.1)
       print("Tie")
   elif a == "rock" :
        if b == "scissors" :
            s(0.1)
            print(x)
            U+=1
        else :
            s(0.1)
            print(y)   
            C+=1
   elif a == "paper":
       if b == "rock" :
           s(0.1)
           print(x)
           U+=1
       else :
           s(0.1)
           print(y)
           C+=1
   else :
       if b == "paper":
           s(0.1)
           print(x)
           U+=1
       else :
           s(0.1)
           print(y)
           C+=1                   

while True:
    s(0.5)
    print("Type Rock, Paper or Scissors , or q to Quit")
    while True :
        u = input(":").strip().lower() #User Choice
        if u not in list and u != "q" :
            s(0.3)
            print("Invalid, try again !")  
            continue
        t+=1
        break      
    if u == "q":
        t-=1
        s(0.3)
        print("Goodbye :")
        s(0.5)
        print(f"Total Turns : {t}")
        print(f"User : {U}\nComputer : {C}")   
        break     
    c = random.choice(list) #Computer Choice
    print(f"Computer picks {c}")
    Cond(u,c)
      

