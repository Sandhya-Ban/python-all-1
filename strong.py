
'''
n=int(input("enter a number:"))
s=0
bkp=n
while n>=1:#145
    r=n%10#
    n1=r
    f=1
    while n1>0:
        f=f*n1
        n1=n1-1
    s=s+f
    n=n//10
    
if s==bkp:
    print("yes")
else:
    print("no")
'''

#exercise1

'''
n=int(input("enter a value:"))
if n==0 or n<=50:
    ch=n*0.50
elif n==51 or n<=150:
    ch=n*0.75
elif n==151 or n<=250:
    ch=n*1.20
else:
    ch=n*0.50
s=ch+(ch*20/100)
cprint(s)
'''
#perfect
'''
n=(int(input("enter a number:")))
d=1
s=0
while d<=n//2:
    if n%d==0:
        s=s+d
    d=d+1
if s==n:
    print("perfect")
else:
    print("no")
'''
#perfect num range
'''
n=1
while n<=1000:
    d=1
    s=0
    while d<=n//2:
        if n%d==0:
            s=s+d
        d=d+1
    if s==n:
        print(n)
    n=n+1
'''


#strong number range
'''
n1=int(input("enter starting range:"))
n2=int(input("enter ending range:"))
while n1<=n2:
    bkp=n1
    s=0
    while bkp>0:
        t=bkp%10
        f=1
        while t>0:
            f=f*t
            t=t-1
        s=s+f
        bkp=bkp//10
            
    if s==n1:
        print(n1)
    n1=n1+1
'''
#amstrong number
'''
n=int(input("enter a number:"))#45
d_cnt=0
bkp=n
while n>0:
    n=n//10
    d_cnt=d_cnt+1
s=0
n=bkp
while n>0:
        t=n%10
        s=s+t**d_cnt
        n=n//10
if s==bkp:
        print("Amstrong")
else:
        print("no")
'''

#amstrong range
'''
n1=int(input("enter a starting range:"))#1
n2=int(input("enter ending range:"))    #10
while n1<=n2:#1<=100   #1<=10
    d_cnt=0
    bkp=n1#1
    while n1>0:#1>0
        n1=n1//10#1//10=0
        d_cnt=d_cnt+1#1
    n1=bkp#n1=1
    s=0
    k=n1
    while k>0:
        t=k%10
        s=s+t**d_cnt
        k=k//10
    if s==n1:
        print(n1)
    
    n1=n1+1
 '''

#strong
'''
n=int(input('enter a number:'))
bkp=n
s=0
while n>0:
    f=1
    
    t=n%10
    while t>1:
        f=f*t
        t=t-1
    s=s+f
    n=n//10
if s==bkp:
        print('strong')
else:
        print('no')

'''
# remove duplicate values from list
'''
L=[1,2,2,2,3,3,3,4,4,4]
K=[]
for i in L:
    if i not in K:
          K.append(i)

print(K)
'''
#nth prime
'''
n=int(input('enter a number:'))
num=2
prime_cnt=0
while True:
    d=1
    cnt=0
    while d<=num:
        if num%d==0:
            cnt=cnt+1

        d=d+1
    if cnt==2:
        prime_cnt=prime_cnt+1
    if prime_cnt==n:
        print(num)
        break
    num=num+1
'''

# nth fibanocci series
'''
n=int(input('enter nth series:'))
a=0
b=1
print(a,b,end=' ')
i=1
while i<=n-2:
    c=a+b
    a=b
    b=c
    print(c,end=' ')
    i=i+1
'''
#fibanocii num or not
'''
n=int(input('enter a number:'))
a=0
b=1
while True:
    c=a+b
    if c==n or n==0:
        print('fibanocii')
        break
    elif c>n:
        print('no')
        break
    a=b
    b=c
'''

'''
#nth fibanocii num is even or odd
n=int(input("enter a nth number:"))#2
a=0
b=1
i=1
while i<=n-2:#1<=0
    c=a+b
'''
# first 100 in rev

''' 
n=100
while n>=1:
    print(n,',',end="")
    n=n-1
'''

# sum of first even 25 numbers
'''
n=25
sum=0
i=1
while i<=50:
    if i%2==0:
        sum=sum+i
    i=i+1
print(sum)
'''

# table
'''
n=int(input('enter a table:'))
for i in range(1,11):
    print(n,"*",i,'=',n*i)
        
'''

#prime or not
'''
n=int(input('Enter a nummber:'))
i=1
cnt=0
while i<=n:
    if n%i==0:
        cnt=cnt+1
    i=i+1
if cnt==2:
    print('prime')
else:
    print('not prime')
    
'''

# 1 to 10 prime numbers      
x = [1,3,5,80,3,2,4,6,2]
def is_prime(n):
    if n<2:
        return False
    for i in range(2,n):
        if n%i==0:
            return False
total=0
for i in range(len(x)):
    if is_prime(i):
        total=total+x[i]
print('prime = ',total)
        
 







