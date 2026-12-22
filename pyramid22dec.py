import __main__
if __name__ == "__main__":
    print("================Pyramid Pattern===============")
    rows = int(input("Enter Rows: "))
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        for j in range(1, i):
            print("*", end=" ")
        print()
    print("==============================================")
    rows2 = int(input("Enter number of rows: "))
    for i in range(1, rows2+1):
        for j in range(1, rows2-i+1):
            print(" ", end=" ")
        k = 1
        for j in range(1, i+1):
            print(k, end=" ")
            k +=1
        k = i - 1
        for j in range(1, i):
            print(k, end=" ")
            k -=1
        print()