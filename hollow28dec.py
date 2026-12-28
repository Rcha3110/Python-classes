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