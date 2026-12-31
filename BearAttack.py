b = 100
s = 10
y = 50
w = 20
t = 1
print("A wild bear encounter!!!")
print("—————————————————————————")
print("Actions :")
print("1.Attack")
print("2.Heal")
print("3.Defense")
print("4.Run!!")
print("------------")

while b > 0 :
    print(f"Bear HP : {b}")
    print(f"Your HP : {y}")
    print(f"=======Turn {t}=======")
    a = int(input("Your Action :"))
    t = t + 1
    if a == 1 :
        print(f"You attack the bear---{s} damage")
        b = b - s
        print(f"The bear attacks-----{w} damage")
        y = y - w
    elif a == 2 :
        print("You use Heal-------50 HP gained")
        y = y + 50
        if y <= 80 :
            print(f"The bear attacks------{s} damage")
            y = y - s
        else : 
            print("Bear Attacks!! Critical Hit-----50 damage")
            y = y - 50  
    elif a == 3 :
        print("The bear attacks-----blocked")          
    elif a == 4 :
        print("You Ran successfully!!!")
        break  
    elif a == 9 :
        print("You used Magic-----??? damage--WHAT!!")   
        b = b - 999   
    else : 
        print(f"You did Nothing, the bear attacks---{w} damage--DUMBASS MOVE!")    
        y = y - w
    print("------------")    
    if y <= 0 :
        print("You took a massive hit---You feel numb")
        print("DEATH!!!")
        break
if b <= 0 :
    print("The bear fell")
    print("You have defeated the Bear")   
elif y <= 0 :
    print("Rest In Peace")    
else : 
    print("Coward")    


    
     
        

        

