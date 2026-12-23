import __main__
if __name__ == "__main__":
    #New pattern
    rows = int(input("Enter rows: "))
    for i in range(1, rows + 1):
        for j in range(1, rows -i +1):
            print(" ", end=" ")
        for j in range(1, i+1):
            print("*", end=" ")
        print()