import time

def S(a):
    time.sleep(a)

Main = []
holder = []
t,u,r = 0,0,0
def Show():
    for i in range(len(Main)):
        print(Main[i])
        S(0.5)

def Add():
    m = input("Add Line\n:") 
    Main.append(m)
    holder.clear()

def Undo():
    global u
    if len(Main) != 0 :
        holder.append(Main[len(Main)-1])
        Main.pop()
        Show()
        u+=1
    else :
        print("No lines to Undo")    
    
def Redo():
    global r
    if len(holder) != 0 :
        Main.append(holder[len(holder)-1])
        holder.pop()
        Show()
        r+=1
    else :
        print("No lines to Redo")    

print("Note :")
S(1.5)

def Options():
    print("1.Show")
    S(0.5)
    print("2.Add")
    S(0.5)
    print("3.Undo")
    S(0.5)
    print("4.Redo")
    S(0.5)
    print("5.Quit")
    S(0.5)
    print("6.Options")

Options()

while True:
    t+=1
    while True:
        try :
            a = int(input("Enter Your Choice :"))
            break
        except ValueError :
            print("Invalid Choice")
    if a == 1 :
        Show()
    elif a == 2 :
        Add()  
    elif a == 3 :
        Undo() 
    elif a == 4 :
        Redo()
    elif a == 5 :
        print("Quiting Note...")
        print("Summary :")  
        print(f"Total Turns : {t}\nTotal Undo usage : {u}\nTotal Redo usage : {r}")  
        break
    elif a == 6 :
        Options() 
    else :
        print("Invalid")          
    


        
        