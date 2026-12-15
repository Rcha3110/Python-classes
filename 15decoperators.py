import __main__

if __name__ == '__main__':
    #---------------ARITHEMATIC OPERATORS----------------------------
    a = 5
    b = 7
    print(a+b)
    print(a-b)
    print(a*b)
    print(a/b) #q(float)
    print(a//b) #q(int towards negative infinity)
    print(a%b)
    print(a**b)

    #----------------ASSIGNMENT OPERATORS----------------------------
    c = 10
    c += 10 #c = c+10 --> c should be added 10 and assigned to c
    print(c)
    c -= 5
    print(c)
    c *= 10 
    print(c)
    c /= 20
    print(c)
    c //= 2
    print(c)
    c %= 10
    print(c)
    c **= 4
    print(c)

    #--------------COMPARISON OPERATOR-------------------
    #RETURNS OUTPUT IN BOOLEAN MANNER 
    a = 10
    b = 5
    c = 10
    print(a == b)
    print(a != b)
    print(a > b)
    print(a < b)
    print(a >= b) #print(a > b) or (a==b)
    print(a <= b) #print(a < b) or (a==b)

    #-------------CONDITIONAL OPERATOR-------------------
    #MULTIPLE CONDITIONS CAN BE WRITTEN 
    print((a < b) or (a > c) or (a >=c))  
    print((a < b) and (a>c) and (a == c))
