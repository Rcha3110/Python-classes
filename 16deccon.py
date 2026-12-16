import __main__
if __name__=='__main__':
    n= 69
    if n>=85:
        print("distinction")
    elif n >= 60:
        print("First Class")
    elif n >= 45:
        print("Second class")
    elif n >= 35:
        print("just pass")
    else:
        print("FAIL")
#Only one answer for many conditions.
nm = 11
result = "even" if nm % 2 == 0 else "odd"
print(result)
#----------------
marks = 7
res = "dist" if marks >=85 else "first" if marks >=60 else "second" if marks >=45 else "just pass" if marks >=35 else "fail"
print(res)
#----------------------------NESTED IF-ELSE CONDITION---------------------
a = 12
b = 6
c = 90
if a > b:
    if a > c:
        print(a)
    else:
        print(c)
else:
    if b > c:
        print(b)
    else:
        print(c)
#try tracing when you're not able to understand with various places. It works.
i = 0
# for i in range(1000): #--> helper function
#     print(i)
for i in range(5,5,1):
    print(i)
for i in range(5,1,-2):
    print(i)
for i in range(5):
    print(i)