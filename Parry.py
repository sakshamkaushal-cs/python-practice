import random
import time

attack = ["Quick Slash","Delayed Overhead Slam","Feint"]
p,P = 50,200 #Player and Boss Posture
t = 0
_ = "-"*55

def turn():
    _2 = "-"*(56 - len(str(t)))    
    print(_,f"Turn {t}",_2)
     

def align(x):
    if x >= 100 :
            y = 20
    elif x >= 10 :
       y = 21
    else :
        y = 22
    return y

def Posture():                    
    m,n = align(P),align(p)        
    print("Posture :")
    print("-"*37)
    print("|"," "*33,"|")
    print("|",f"Boss   : {P}"," "*m,"|")
    print("|"," "*33,"|")
    print("|",f"Player : {p}"," "*n,"|")
    print("|"," "*33,"|")
    print("-"*37)

while True :
    t+=1
    turn()
    print()
    Posture()
    a = input()
    P = max(P-10,0)
    p = max(p-10,0)
    