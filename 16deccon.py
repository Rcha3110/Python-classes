import __main__
if __name__=='__main__':
    n= int(input("Enter marks: "))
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