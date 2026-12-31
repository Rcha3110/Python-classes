import __main__
print("------------Count the digits------------")
def count_digit(n):
    count = 0
    while n!=0:
        n//=10
        count+=1
    return count
if __name__ == "__main__":
    n = abs(int(input("Enter n: ")))
    x = count_digit(n)
    print(x)
print("------------Reverse the digits------------")
def reverse_digit(n):
    rev = 0
    while n!=0:
        rem=n%10
        rev=(rev * 10)+rem
        n//=10  
    return rev
if __name__ == "__main__":
    n = abs(int(input("Enter n: ")))
    x = reverse_digit(n)
    print(x)
print("------------------ Whether the given number is palindrome or not -----------------")
def reverse_digit(n):
    rev = 0
    temp = n
    while n!=0:
        rem=n%10
        rev=(rev * 10)+rem
        n//=10  
    if temp==rev:
        print("Its palindrome")
    else:
        print("It's not")
if __name__ == "__main__":
    n = abs(int(input("Enter n: ")))
    reverse_digit(n)
print("======Another approach======")
def reverse_digit(n):
    rev = 0
    while n!=0:
        rem=n%10
        rev=(rev * 10)+rem
        n//=10  
    return rev
if __name__ == "__main__":
    n = abs(int(input("Enter n: ")))
    reverse = reverse_digit(n)
    if n == reverse:
        print("It's a palindrome")
    else:
        print("It's not")
    