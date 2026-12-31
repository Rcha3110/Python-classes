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
                print("R",end=" ")
            elif i ==2 and j==2:
                print("C", end=" ")
            elif i ==2 and j==3:
                print("H",end=" ")
            elif i ==2 and j==4:
                print("A",end=" ")
            elif i ==2 and j==5:
                print(" ",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")
        for j in range(0,7):
            if i==1 and j%3==0 or (i==0 and j%3!=0) or (i-j==2) or (i+j==8) :
                print("*", end=" ")
            elif i==2 and j==1:
                print("H",end=" ")
            elif i ==2 and j==2:
                print("E", end=" ")
            elif i ==2 and j==3:
                print("M",end=" ")
            elif i ==2 and j==4:
                print("I",end=" ")
            elif i ==2 and j==5:
                print(" ",end=" ")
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
        else:
            print(i)
    print()
    print("-----Another approach--------")
    n=int(input("Enter a number: "))
    for i in range(1,n+1):
        if i%2!=0:
            print(i, i+1)
    print("Approach3")
    n=int(input("Enter a number: "))
    for i in range(1,n+1,2):
        print(i, i+1)
    print()