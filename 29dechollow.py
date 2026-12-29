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