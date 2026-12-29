import __main__
if __name__=="__main__":
    rows=5
    for i in range(1,rows+1):
        for j in range(1,rows+1):
            if i ==1 or i ==5 or j==1 or j ==5:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    print("========Diagonal, and line at center======")
    rows = 5
    for i in range(1, rows + 1):
        for j in range(1, rows+1):
            if i==1 or i==rows or j==1 or j ==rows or i==j or rows+1-i==j or j==(rows+1)/2:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    print("===================RCB====================")
    rows=5
    for i in range(1,rows+1):
        for j in range(1, 4):
            if j ==1 or i==1 or i ==3 or (j==3 and i<=3) or i-j==2:
                print("*", end=" ")
            else:
                print(" ",end=" ")
        print(" ", end=" ")
    
        for j in range(1, 4):
            if j==1 or i==1 or i==rows:
                print("*", end=" ")
            else:
                print(" ",end=" ")
        print(" ", end=" ")
    
        for j in range(1, 4):
            if j==1 or i==1 or i==rows or i==(rows+1)/2 or j==3:
                print("*", end=" ")
            else:
                print(" ",end=" ")
        print()
    print("==========AARCHA SAJU==========")
    rows=5
    for i in range(1,rows+1):
        for j in range(1,4):
            if i==1 or i==(rows+1)/2 or j==1 or j==3:
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")
        
        for j in range(1,4):
            if i==1 or i==(rows+1)/2 or j==1 or j==3:
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1, 4):
            if j ==1 or i==1 or i ==3 or (j==3 and i<=3) or i-j==2:
                print(".", end=" ")
            else:
                print(" ",end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if i == 1 or i ==rows or j==1:
                print(".", end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if j==1 or j ==3 or i == (rows+1)/2:
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if i==1 or i==(rows+1)/2 or j==1 or j==3:
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if i==1 or i==3 or i==5 or (j==1 and i<=3) or (j==3 and 3<=i<=5):
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if i==1 or i==(rows+1)/2 or j==1 or j==3:
                print(".",end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")

        for j in range(1,4):
            if i ==1 or j==2 or (i==5 and j<=2):
                print(".", end=" ")
            else:
                print(" ", end=" ")
        print(" ", end=" ")
        
        for j in range(1,4):
            if j==1 or j ==3 or i==rows:
                print(".", end=" ")
            else:
                print(" ", end=" ")
        print()
                
    
    

   
        
