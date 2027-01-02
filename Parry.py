import random
import time

attack = ["Quick Slash","Delayed Overhead Slam","Feint"]
p,P = 50,200 #Player and Boss Posture
t = 0
_ = "-"*55

def Posture():                    
    global p,P
    print("Posture :")
    print("-"*37)
    print("|"," "*33,"|")
    print("|",f"Boss   : {P}"," "*20,"|")
    print("|"," "*33,"|")
    print("|",f"Player : {p}"," "*21,"|")
    print("|"," "*33,"|")
    print("-"*37)

while True :
    t+=1
    print(_,f"Turn {t}",_)
    print()
    Posture()
    a = input()