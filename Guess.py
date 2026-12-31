import time
import random
f = 1
def s(a) :
    time.sleep(a)

def o() :
    while True :
        try :
            y = int(input("Your Guess :"))
        except ValueError :
            print("Invalid !") 
        if y > 999 :
            if y < 10000 :
                return y
                break
            print("Invalid !")  
            continue  
        print("Invalid !")        

print("Guess a Four Digit Password Game") 
print("NOTE : Does Not Start with 0")
print("HINT : Only Distinct Digits")
s(2)

b,c,d = random.sample(range(0,10),3)

while True :
    a = random.randint(1,9)
    if a == b :
        print("")
    elif a == c :
        print("")
    elif a == d :
        print("")
    else :
        break                                               


while True :
    B = 0
    C = 0
    print("—"*58,f"Turn {f}","—"*58)
    f+=1  
    e = [a,b,c,d]
    y = o()
    q = str(y)
    x = int(q[0])
    y = int(q[1])
    z = int(q[2])
    w = int(q[3])
    for i in e :
        if x == i :
            if x == a :
                B+=1
            else :
                C+=1
        if y == i :
            if y == b :
                B+=1
            else :    
                C+=1
        if z == i :
            if z == c :
                B+=1
            else :
                C+=1
        if w == i :
            if w == d :
                B+=1
            else :
                C+=1
    C = min(C,4) 
    B = min(B,4)           

    if x==a and y==b and z==c and w==d :
        print(f"You have Correctly guessed the Password in {f-1} turns")    
        break       
    else :
        print("Bulls :",B)
        print("Cows  :",C)    

    
    