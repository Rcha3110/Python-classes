import __main__
if __name__=="__main__":
    for i in range(1,10):
        if i ==              5:
            pass   # when we want to do nothing (not to give any output), then we use pass - it's just a placeholder.
        print(i)
    for i in range(1,10):
            if i == 5:
                continue   # skips the current iteration and continues to execute next i  teration 
            print(i)
    for i in range(1,10):
            if i == 5:
                break   # skips the entire loop
            print(i)
    for i in range(1,10):
                if i == 5:
                    pass
                print(i)
    else:           # for else -> when the condition goes false, it goes to else and executes it. Else belongs to for loop here. If continue is use it doesnt affect the loop but if break is used it skips else condition also.
        print("loop ended")     # inside for condition is there na if i - 4 print 4 but after execution of everything the condition would be false. so that time else is executed
    print("--------------------")   
    for i in range(5):
        for j in range(5):
            print("*",end=" ")
        print()   
    print("--------------------") 
    for i in range(5):
            for j in range(5):
                 print(j,end=" ")
            print() 
    print("--------------------") 
    for i in range(5):
        for j in range(5):
            print(i,end=" ")
        print()    
    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        for j in range(1,i+1):
            print("*",end=" ")
        print()    

    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        k = rows+1-i                       
        for j in range(1,i+1):
            print(k,end=" ")
            k+=1
        print()
    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        k = i
        for j in range(1,i+1):
            print(k,end=" ")
            k -=1
        print() 
    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        k = i
        for j in range(1,i+1):
            print(k,end=" ")
            k +=1
        print() 
    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        k = i
        for j in range(1,i+1):
            print(k,end=" ")
        print()  
    print("--------------------") 
    rows = int(input("Enter rows: "))
    for i in range(1,rows+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print() 
    

