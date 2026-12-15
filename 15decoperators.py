import __main__

if __name__ == '__main__':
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

