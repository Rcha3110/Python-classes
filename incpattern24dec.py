import __main__
if __name__=="__main__":
    rows = 5
    k = 1
    for i in range(1, rows+1):
        for j in range(1, i+1):
            print(k, end=" ")
            k+=1
        print()
    rows = 5
    k = 1
    for i in range(1, rows+1):
        for j in range(1, i+1):
            if k %2 == 0:
                print(0, end=" ")
            else:
                print(1, end=" ")
            k+=1
        print()
    print("=====AbCdEf==========")
    rows = 5
    k = 1
    u_chr = 64 #from 65 upper case alphabets begin
    l_chr = 96 #from 97 lower case alphabets begin
    for i in range(1, rows+1):
        for j in range(1, i+1):
            if k %2 == 0:
                print(chr(k+l_chr), end=" ")
            else:
                print(chr(k+u_chr), end=" ")
            k+=1
        print()
    print("==========uppercase characters============")
    rows = 5
    k = 65   # u_chr = 64 #from 65 upper case alphabets begin
    # l_chr = 96 #from 97 lower case alphabets begin
    for i in range(1, rows+1):
        for j in range(1, i+1):
            if k %2 == 0:
                print(chr(k), end=" ")
            else:
                print(chr(k), end=" ")
            k+=1
        print()
    print("==========another approach of AbCdEf=============")
    rows = 5
    k = 65   # u_chr = 64 #from 65 upper case alphabets begin
    # l_chr = 96 #from 97 lower case alphabets begin
    for i in range(1, rows+1):
        for j in range(1, i+1):
            if k %2 == 0:
                print(chr(k+32), end=" ")
            else:
                print(chr(k), end=" ")
            k+=1
        print()
    print("==============lowercse===========")
    rows = 5
    k = 65   # u_chr = 64 #from 65 upper case alphabets begin
    # l_chr = 96 #from 97 lower case alphabets begin
    for i in range(1, rows+1):
        for j in range(1, i+1):
            if k %2 == 0:
                print(chr(k+32), end=" ")
            else:
                print(chr(k+32), end=" ")
            k+=1
        print()
    print("===============christmas triangle=================")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, rows-i+1):
            print("",end=" ")
        for j in range(1,i+1):
            print("*",end=" ")
        print()
    print("=================reverse right angle triangle from right=========")
    rows = 5
    for i in range(1, rows+1):
        for j in range(1, i):
            print(" ", end=" ")
        for j in range(1, rows+2- i):
            print("*", end=" ")
        print()
    print("================123345456756789=================")
    rows=5
    for i in range(1, rows+1):
        k=i
        for j in range(1, i+1):
            print(k, end=" ")
            k+=1
        print()
    print("=============or---->")
    rows=5
    for i in range(1, rows+1):
        for j in range(i, i*2):
            print(j, end=" ")
        print()