import random 
import time 
b = 1000
y = 100
t = 1
s = 100
m = 100
w = ["Light Attack","Heavy Attack","Heal"]
q = ["1.Attack","2.Magic","3.Dodge","4.Block"]
A = ["1.Light Attack---10 SP","2.Heavy Attack---30 SP"]
M = ["1.Fire Ball---30 MP","2.Holy Slash---70 MP---50 SP","3.Self Heal---50 MP"]
print("You came across the Shadow Knight")

while b > 0 :
    time.sleep(0.8)
    print(f"—————————————Turn {t}—————————————")
    I = [ f"Shadow Knight : {b} HP---(Max : 1200 HP)",f"Player        :  {y} HP---(Max : 300 HP)", f"Player Stamina:  {s} SP---(Max : 200 SP)", f"Player Mana   :  {m} MP---(Max : 200 MP)"]
    for i in I :
        print(i)
        time.sleep(0.5)
    t = t + 1
    time.sleep(0.2)
    print("Choose your Action")
    for i in q :
        print(i)
    a = int(input("Your Action :"))
    
    if a == 1 :
        print("You chose to attack")
        time.sleep(0.3)
        print("ATTACK OPTIONS")
        for i in A :
            print(i)
        time.sleep(1)    
        c = int(input("Choose Attack :"))
        if c == 1 :
            if s >= 10 :
                if random.random() < 0.15 :
                    print("Player used Light Attack---!Critical Hit!-----100 damage!") 
                    b = b - 100 
                else :
                    print("Player used Light Attack-----30 damage!")
                    b = b - 30
                s = s - 10
            else :
                print("Player couldn't swing the sword-----Insufficient Stamina!")
                s = min(s + 10, 200)    
        elif c == 2 :
            if s >= 30 :
                if random.random() < 0.20 :
                    print("Player used Heavy Attack---!Critical Hit!-----200 damage!")
                    b = b - 200
                else :    
                    print("Player used Heavy Attack-----70 damage!")
                    b = b - 70
                s = s - 30
            else :
                print("Player couldn't swing the sword-----Insufficient Stamina!")
                s = min(s + 10, 200)    
        else :
            print("Player got confused and didn't move")   
        
        if b <= 0 :
            time.sleep(1)
            print("!Shadow Knight fell!")
            print("!Well Done Player!")              
            break

        Q = random.choice(w)
        time.sleep(0.5)
        print(f"Shadow Knight used {Q}")
        z = w.index(Q)
        time.sleep(0.3)
        if z == 0 :
            print("Player took 20 damage!")
            y = y - 20
        elif z == 1 :
            print("Player took 40 damage")
            y = y - 40
        elif z == 2 :
            print("Shadow knight used Heal-----recovered 40 HP") 
            b = min(b + 40, 1200)     
               
    if a == 2 :
        print("You chose to use Magic")
        time.sleep(0.3)
        print("MAGIC OPTIONS")
        for i in M :
            print(i)
        time.sleep(1)    
        r = int(input("Choose Magic :"))
        if r == 1 :
            if m >= 30 :
                print("Player used Fire Ball-----120 damage")
                b = b - 120
                m = m - 30
            else :
                print("Player failed to use Fire Magic-----Insufficient Mana!")

            if b <= 0 :
                time.sleep(1)
                print("!Shadow Knight fell!")
                print("!Well Done Player!")              
                break

            Q = random.choice(w)
            time.sleep(0.5)
            print(f"Shadow Knight used {Q}")
            z = w.index(Q)
            time.sleep(0.3)
            if z == 0 :
                print("Player took 20 damage")
                y = y - 20
            elif z == 1 :
                print("Player took 40 damage!")
                y = y - 40
            elif z == 2 :
                print("Shadow knight used Heal-----recovered 40 HP") 
                b = min(b + 40, 1200)     

        elif r == 2 :
            if m >= 70 :
                if s >= 50 :
                    if random.random() < 0.1 :
                        print("Player used Holy Slash---!Critical Hit!-----400 damage!")
                        b = b - 400
                    else :
                        print("Player used Holy Slash-----250 damage!")
                        b = b - 250
                    s = s - 50
                    m = m - 70
                else :
                    print("Player couldn't swing the Holy magified sword-----Insufficient Stamina!")
            else :
                print("Player failed to use Holy Magic-----Insufficient Mana!")
            
            if b <= 0 :
                time.sleep(1)
                print("!Shadow Knight fell!")
                print("!Well Done Player!")              
                break

            time.sleep(0.3)
            if random.random() < 0.2 :
                print("Shadow knight used Heal-----recovered 40 HP")                 
                b = min(b + 40, 1200)
            else :         
                print("Player has Holy traces around the sword-----Shadow Knight didn't attack!!!")    

        elif r == 3 :
            if m >= 50 :
                if y <= 220 :
                    print("Player used Self Heal-----80 HP recovered!")
                    y = y + 80
                else :
                    Y = 300 - y
                    print(f"Player used Self Heal-----{Y} HP recovered!")
                    y = 300
                m = m - 50    
            else :
                print("Player failed to use Healing Magic-----Imsufficient Mana!")
            
            if b <= 0 :
                time.sleep(1)
                print("!Shadow Knight fell!")
                print("!Well Done Player!")              
                break
             
            time.sleep(0.3)
            print("Shadow Knight let Player heal")            

    if a == 3 :
        S = random.randint(30,70)
        print(f"Player chose to Dodge the attack and conserve Stamina-----{S} SP recovered!")
        time.sleep(0.3)
        s = min(s + S, 200)

        if b <= 0 :
            time.sleep(1)
            print("!Shadow Knight fell!")
            print("!Well Done Player!")              
            break

        if random.random() < 0.3 :
            time.sleep(0.3)
            x = random.randint(20,50)
            print(f"Shadow Knight attackd Player---Dodge failed---{x} damage taken!")
            y = y - x
        else :
            time.sleep(0.3)
            print("Player dodged successfully!")            

    if a == 4 :
        N = random.randint(30,70)
        print(f"Player chose to block the attack and conserve Mana-----{N} MP recovered!") 
        time.sleep(0.3)        
        m = min(m + N, 200)

        if b <= 0 :
            time.sleep(1)
            print("!Shadow Knight fell!")
            print("!Well Done Player!")              
            break

        if random.random() < 0.1 :
            time.sleep(0.3)
            e = random.randint(10,30)
            print(f"Player failed to block the hit perfectly-----{e} damage taken!")
            y = y - e
        else :
            time.sleep(0.3)
            E = random.randint(1,10)
            print(f"Player blocked the attack almost perfectly-----{E} damage taken!")
            y = y - E

    if y <= 0 :
        if b > 0 :
            time.sleep(0.5)
            print("Player took a massive hit!!!-----!DEATH!")          
            break
        else :
            time.sleep(0.5)
            print("!Shadow Knight fell!")
            print("But at what cost")
            print("Rest in Peace,Player")

    if b >=700 and random.random() < 0.001 :
        time.sleep(0.3)
        print("A dark energy gathered around Shadow Knight")
        time.sleep(0.3)
        print("Shadow Knight used Shadow Ball")
        time.sleep(0.3)
        print("Player saw Death!!!-----Rest in Peace")
        break
    if b < 700 and random.random() < 0.01 :
        time.sleep(0.3)        
        print("A dark energy gathered around Shadow Knight")
        time.sleep(0.3)                
        print("Shadow Knight used Shadow Ball")
        time.sleep(0.3)
        print("Player saw Death!!!-----Rest in Peace")
        break
    


                
        


     
