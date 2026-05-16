'''n=int(input("enter a number:"))
while n>=1:
    print(n)
    n=n-1
'''
# sum of even 
'''i=1
sum=0
while i<=100:
    if i%2==0:
        sum=sum+i
    i=i+1
print(sum)
'''
#fact
'''
n=int(input("enter a num:"))
f=1
while n>=1:
    f=f*n 
    n=n-1
print(f)
'''
'''
i=116
while i<=50:
    if i%2==0:
        print(i)
    i=i+1
   
'''
# sum  of digits
'''
n=int(input("enter a number:"))
s=0
while n>0:
    r=n%10
    s=s+r
    n=n//10
print(s)
'''

# table
'''
n=int(input("enter which table do you want:"))
i=1
while i<=10:
    print(n,'*',i,'=',i*n)
    3
    i=i+1
    
# factors
'''
'''
n=int(input("enter a number:"))
i=1
while i<=n:
    if n%i==0:
        print(i)
    i=i+1

'''
'''
#reverse of number
n=int(input('enter a number:'))
while n>0:
    p=n%10
    q=n//10
    print(p,end='')
    print(q)
'''
# password
'''
passwords=[123,546,768,987,9088]
while True: 
     my_password=int(input("enter your password:"))
     if my_password in passwords:
         print("your password is correct")
         print("WELCOME")
         break
     else:
         print("incorrect try again")
'''
#prime number
'''
n=int(input("enter a number:"))
d=2
while d<=n//2:
   if n%d==0:
      print("not prime")
      break
   d=d+1

else:
   print("prime")
'''
         





























































