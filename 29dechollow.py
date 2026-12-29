import __main__
if __name__=="__main__":
    for i in range(0,6):
        for j in range(0,7):
            if i==1 and j%3==0:
                print(" ", end=" ")
            else:
                print("*", end=" ")
        print()
    print("--------Heart--------")
    for i in range(0,6):
        for j in range(0,7):
            if i==1 and j%3==0 or (i==0 and j%3!=0) or (i-j==2) or (i+j==8) :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    for i in range(5,-1,-1): #Ulta heart
        for j in range(0,7):
            if i==1 and j%3==0 or (i==0 and j%3!=0) or (i-j==2) or (i+j==8) :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    print("----------Name inside heart----------")
    for i in range(0,6):
        for j in range(0,7):
            if i==1 and j%3==0 or (i==0 and j%3!=0) or (i-j==2) or (i+j==8) :
                print("*", end=" ")
            elif i==2 and j==1:
                print("T",end=" ")
            elif i ==2 and j==2:
                print("R", end=" ")
            elif i ==2 and j==3:
                print("U",end=" ")
            elif i ==2 and j==4:
                print("M",end=" ")
            elif i ==2 and j==5:
                print("P",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")
        for j in range(0,7):
            if i==1 and j%3==0 or (i==0 and j%3!=0) or (i-j==2) or (i+j==8) :
                print("*", end=" ")
            elif i==2 and j==1:
                print("C",end=" ")
            elif i ==2 and j==2:
                print("H", end=" ")
            elif i ==2 and j==3:
                print("I",end=" ")
            elif i ==2 and j==4:
                print("N",end=" ")
            elif i ==2 and j==5:
                print("A",end=" ")
            else:
                print(" ", end=" ")
        print()
    print("---Q1. Program to print all natural number upto n---")
    n=int(input("Enter a number: "))
    for i in range(1,n+1):
        print(i,end=" ")
    print()
    print("------------------------------------------------------")
    print("---Q2. Program to print even natural number upto n---")
    n=int(input("Enter a number: "))
    for i in range(1,n+1):
        if i%2==0:
            print(i,end=" ")
    print()
    print("-----------------------------------------------------")
    n=int(input("Enter a number: "))
    for i in range(1,n+1):
        if i%2!=0:
            print(i, end=" ")
        if i%2==0:
            print(i)
    print()