#reverse of given number
'''
n=int(input("enter a number:"))
rev=0
while n>0:
    t=n%10
    rev=rev*10+t
    n=n//10
print(rev)
'''
#palindrome
'''
n=int(input("enter a number:"))
rev=0
bkp=n
while n>0:
    t=n%10
    rev=rev*10+t
    n=n//10
if rev==bkp:
    print("palindrome")
else:
    print("not a palindrome")
'''
#palindrome range
n1=int(input("enter a starting number:"))
n2=int(input("enter a ending number:"))
while n1<=n2:
    rev=0
    bkp=n1
    while bkp>0:
        t=bkp%10
        rev=rev*10+t
        bkp=bkp//10
    if rev==n1:
        print(rev)
    n1=n1+1
