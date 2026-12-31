import time

b = 10000

def S():
    print("Your Current Balance is",b)

def D(a):
    q = b
    q+=a
    return q

def W(a):
    if a <= b :
        q = b
        q-=a
        return q
    else :
        print("Insufficient Balance")

w = ["1.Check Balance","2.Deposite Amount","3.Withdraw Amount","4.Close"]        

while 1 > 0 :
    time.sleep(0.7)
    print("Welcome to ATM")
    print("Please Select Your Action")
    for i in w :
        print(i)
    time.sleep(0.5)    
    e = int(input("Your Action :"))   

    if e == 1 :
        S()
    elif e == 2 :
        c = int(input("Enter Amount :"))
        time.sleep(0.5)
        b = D(c)
        S()
    elif e == 3 :
        c = int(input("Enter Amount :"))
        time.sleep(0.5)
        x = W(c)
        if isinstance(x,int) :
            b = x
            S()
        else :
            S()
    elif e == 4 :
        print("Closing ATM")
        break
    else :
        print("Wrong Action")        