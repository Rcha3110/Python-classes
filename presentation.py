import __main__
if __name__=="__main__":
    print("==========Pattern1==========")
    rows = 5
    for i in range(1,rows+1):
        for j in range(1, rows+1):
            print("*", end=" ")
        print()
    print("===========Pattern2========")
    for i in range(1, rows+1):
        for j in range(1, i+1):
            print("*", end=" ")
        print()
    print("=========Pattern3=========")
    for i in range(1, rows+1):
        for j in range(1, rows-i+2):
            print("*", end=" ")
        for j in range(1, i+1):
            print(" ", end=" ")
        print()
    print("===========Pattern4========")
    for i in range(1,rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        print()