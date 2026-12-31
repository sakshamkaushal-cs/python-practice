import time
g = 500

def S() :
    while True :
        try :
            a = int(input("How Many Potions do you want ? :"))
            return a
        except ValueError :   
            print("Invalid!!! Use a Number")

q = ["1.Buy Potions","2.Buy Equipments","3.Leave"]            

time.sleep(0.5)
print("Do you want to enter the Shop ?")
time.sleep(0.3)  
while 1 > 0:   
    c = input("Enter the Shop ? :")
    if c == 'Yes' :
        print("Welcome to the Shop")
        time.sleep(0.5)
        print("What do you want to do ?")
        for i in q :
            time.sleep(0.3)
            print(i) 
        while 2 < 8 :
            time.sleep(0.5)
            s = input("Enter Choice :")
            if s == '2' :
                time.sleep(0.5)
                print("Unfortunately, There are no equipment left")
            if s == '3' :
                time.sleep(0.5)
                print("You decied to leave the Shop")
                break
            if s == '1' :
                print(f"You have {g} Gold")
                time.sleep(0.3)
                print("One Potion costs 5 gold")
                A = S()
                t = A*5
                if t > g :
                    print("Insufficient Gold")
                else :
                    g -= t
                    print(f"{A} Potions,that will be {t}")
                    print(f"You are left with {g} Gold")      
            else :
                print("Invalid Choice")      

    elif c == 'No' :
        break
    else :
        print("Yes or No")        

