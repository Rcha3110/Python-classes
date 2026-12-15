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

    #-------------IDENTITY OPERATOR---------------------
    e = [1,2,3,4]
    f = [1,2,3,4]
    print(e==f)
    print(e is f)
    print(id(e))
    print(id(f))
    print(e[0] is f[0])
    print(id(e[0]))
    print(id(f[0]))
'''Lists store references to objects, not the values themselves. So e and f are two separate list objects (hence e is f is False and id(e) != id(f)), but each one holds references to integer objects, and those integers happen to be the same objects.

Why 1 is the same object: small integer caching

CPython pre-creates and reuses integer objects from -5 to 256. Whenever your code uses 1, Python doesn't make a new int, it points to the one already in memory. So:

python
e[0] is f[0]   # True, both point to the same cached int object 1
id(e[0]) == id(f[0])   # True

Output of your code

True     # e == f   -> same values
False    # e is f   -> different list objects
<addr A> # id(e)
<addr B> # id(f), different from A
True     # e[0] is f[0]
<addr C> # id(e[0])
<addr C> # id(f[0]), same as above

Things to note

This is a CPython implementation detail, not a language guarantee. Don't rely on is to compare values; use ==.
With larger numbers, the result can differ:
python
a = [1000]; b = [1000]
print(a[0] is b[0])   # may be True or False

In a single script or code block the compiler may merge identical constants, so it can print True, but in the interactive shell, with separate statements, it often prints False.

Mutable objects behave differently: two lists with equal contents are never the same object unless you assign one to the other (f = e).

Also, your code has inconsistent indentation (the lines after the first are indented), which will raise an IndentationError if you run it exactly as pasted. '''

#------------------MEMBERSHIP OPERATOR-------------------
arr = [1,2,3,4,5]
print(6 in arr)
s = "Hello"
print("l" in s)

''' a = 101
b = 0o10
print(a + b) why is the output 109

The `0o` prefix tells Python that the number is written in **octal** (base 8), not decimal.

So `0o10` means:

```
1 × 8¹ + 0 × 8⁰ = 8
```

Then:

```python
a + b = 101 + 8 = 109
```

**Other prefixes for reference**

| Prefix | Base | Example | Decimal value |
|--------|------|---------|---------------|
| `0b` | Binary (2) | `0b10` | 2 |
| `0o` | Octal (8) | `0o10` | 8 |
| `0x` | Hexadecimal (16) | `0x10` | 16 |
| none | Decimal (10) | `10` | 10 |

You can check this yourself with `print(0o10)`, which outputs `8`. Also note that octal digits only go from 0 to 7, so something like `0o18` would raise a `SyntaxError`.'''