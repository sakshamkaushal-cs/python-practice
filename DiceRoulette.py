import time
import random
h,H = 3,3
t,T = 0,0
f = 1
e,E,b = 0,0,0

def Player(a):
    print("—"*159)
    print(f"For Player {a}") 
    if a == 1 :
        print(f"Chances Left : {h}")
        print(f"Points : {t}")
    elif a == 2 : 
        print(f"Chances Left : {H}")
        print(f"Points : {T}")
    else : 
        print("Invalid!!")
    print("—"*159)   

def Action(a):
    S(0.5)
    print(f"Player {a}, Choose your Number !")
    if a == 1 :
       while True :
        try :
            a = int(input(":"))
            return a
        except ValueError :
            print("Invalid !! Use Numners Only")  

    if a == 2 :
        a = random.randint(1,6)
        S(0.3)
        print(f":{a}")
        return a

def S(a) :
    time.sleep(a)        

print("Rules :")
S(0.5)
print("1. Both players gets 3 chance.")
S(0.5)
print("2. Each turn they may choose a number of the dice.")  
S(0.5)
print("3. When the die is rolled, the number that comes will be the Cursed Number.")
S(0.5)
print("4. If any player had chosen the cursed number, they chance will reduce.")
S(0.5)
print("5. If no chance of any player left, they will die, and other player will win.")
S(0.5)
print("6. If the player had chosen other number, the difference will be added to their points.")
S(0.5)
print("7. To win the game, the player must get 10 points.")    
S(3)

while(True):
    S(0.3)
    Player(1)
    S(0.3)
    Player(2)
    S(0.3)
    print("—"*75,"Turn",f,"—"*79)
    S(0.3)
    f+=1
    b = random.randint(1,6)
    e = Action(1)
    if e > 6 or e < 1 :
        print("!Invalid!")
        continue
    E = Action(2)
    S(0.5)
    print(f"The dice is Rolled......Cursed Number is {b}!")
    S(0.3)
    if e == b :            
        print("Player 1 have Chosen the Cursed Number")
        h = h - 1
        S(0.3)
        if h == 0 :
            print("No Chance Left! Time to die!, Player 1")
            S(0.3)
            print("!!Player 2 Won!!")
        else : 
            print(f"Only {h} Chance Left")
    else :                         
        print(f"Player 1 have chosen {e}")    
        S(0.3)
        t = t +abs(e-b)
        print(f"Gained {abs(e-b)} Points")
    if E == b :    
        print("Player 2 have chosen the Cursed Number")                    
        H = H - 1 
        S(0.3)   
        if H == 0 :    
            print("No Chance Left! Time to die!, Player 2")
            S(0.3)
            print("!!Player 1 Won!!")
        else :
            print(f"Only {H} chance left") 
    else :  
        print(f"Player 2 have chosen {E}")  
        S(0.3)
        T = T + abs(E-b)  
        print(f"Gained {abs(E-b)} Points")
    S(0.3)    
    if h == 0 and h == H :
        print("And Both shall DIE!!!") 
        break
    elif h == 0 :
        print("Congraturations Player 2") 
        break
    elif H == 0 :
        print("Congraturations Player 1")
        break
    S(0.3)    
    if t >= 10 :
        if T >= 10 :
            print("Both Players got 10 points")
            S(0.3)
            print("Congraturations Both Survived!!")
            break
        else :
            print("Player 1 got 10 points")
            S(0.3)
            print("!!Player 1 won!!")
            S(0.3)
            print("Player 2 shall die!")
            break
    elif T >= 10 :
        print("Player 2 got 10 points")
        S(0.3)
        print("!!Player 2 won!!")
        S(0.3)
        print("Player 1 shall die!")
        break






