import __main__
if __name__ == "__main__":
    print("================Pyramid Pattern===============")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        for j in range(1, i):
            print("*", end=" ")
        print()
    print("==============================================")
    rows2 = 5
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
    print("==============================================")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        k = rows
        for j in range(1, i+1):
            print(k, end=" ")
            k -=1
        k = rows +2 - i 
        for j in range(1, i):
            print(k, end=" ")
            k +=1
        print()
    print("==============================================")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        k = rows +1 -i
        for j in range(1, i+1):
            print(k, end=" ")
            k +=1
        k = rows -1
        for j in range(1, i):
            print(k, end=" ")
            k -=1
        print()
    print("==============================================")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows - i +1):
            print(" ", end=" ")
        k = i
        for j in range(1, i+1):
            print(k, end=" ")
            k-=1
        k = 2
        for j in range(1, i):
            print(k, end = " ")
            k +=1
        print()
    print("==================DIAMOND===================================")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows - i +1):
            print(" ", end=" ")
        k = i
        for j in range(1, i+1):
            print(k, end=" ")
            k-=1
        k = 2
        for j in range(1, i):
            print(k, end = " ")
            k +=1
        print()
    for i in range(rows-1, 0,-1):
        for j in range(1, rows - i +1):
            print(" ", end=" ")
        k = i
        for j in range(1, i+1):
            print(k, end=" ")
            k-=1
        k = 2
        for j in range(1, i):
            print(k, end = " ")
            k +=1
        print()
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        for j in range(1, i):
            print("*", end=" ")
        print()
    for i in range(rows-1, 0,-1):
        for j in range(1, rows-i+1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        for j in range(1, i):
            print("*", end=" ")
        print()


