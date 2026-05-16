'''
n=int(input("enter a number:"))
i=1
while i<=n:
    if i*i*i==n:
        print("p")
        break
    i=i+1
else:
     print("np")
'''
'''
ch=input("enter a character:")
S=input("eneter a string:")
if ch in S:
    print("yes")
else:
    print("no")
'''
'''
n=int(input("enter a your marks:"))
if n<60:
    print("fail")
elif n==60 or n<=69:
    print("D")
elif n==70 or n<=79:
    print("c")
elif n==80 or n<=89:
    print("b")
elif n==90 or n<=100:
    print("A")

else:
    print("enter correct marks")
'''
'''
n=int(input("enter a number:"))#5
num=2
prime_cnt=0
while True:
    if num%2==1 or num==2:#6
        d=2
        cnt=0
        while d<=num//2:#6<=6
            if num%d==0:#
                cnt=cnt+1#3
                break
            d=d+1
        if cnt==0:
            prime_cnt=prime_cnt+1#1+1+1
        if prime_cnt==n:
            print(num)
            break    
    num=num+1
'''
#fibanocii
'''
n=int(input("enter a number:"))#0
a=0
b=1
while True:#
    c=a+b#0+1
    if c==n or n==0:
        print("yes")
        break
    if c>n:
        print("no")
        break
    a=b
    b=c
'''
# nth series fibanocii
'''
n=int(input("enter no .of series:"))
a=0
b=1
print(a,b,end=" ")
i=1
while i<=n:
    c=a+b
    print(c,end=" ")
    a=b
    b=c
    i=i+1
'''
#even fibanocii
'''
n=int(input("enter nth even no. of series:"))#4
a=0
b=1

cnt=0
while True:#1<=4 
    c=a+b#3+=5
    if c%2==0:
        cnt=cnt+1#0+1=1
    if cnt==n:
        print(c)
        break
    a=b
    b=c
'''
#prime fibanocii
'''
n=int(input("enter  nth prime fibanocii number:"))
a=0
b=1
cnt2=0
while True:
    c=a+b
    d=1
    cnt=0
    while d<=c:
        if c%d==0:
          cnt=cnt+1
        d=d+1
    if cnt==2:
        cnt2=cnt2+1
        if cnt2==n:
            print(c)
        
    a=b
    b=c
'''
#perfect or not
'''
n=int(input("enter  a number:"))
d=1
s=0
while d<n:
    if n%d==0:
        s=s+d
    d=d+1
if s==n:
    print("perfect")
else:
    print("not perfect")
'''
#perfect num in a given range
'''
n1=int(input("enter  a starting range:"))
n2=int(input("enter a ending range:"))
while n1<=n2:
    d=1
    s=0
    while d<n1:
        if n1%d==0:
            s=s+d
        d=d+1
    if s==n1:
        print(n1)
    n1=n1+1
'''
#strong num or not
'''
n=int(input("enter a num:"))
s=0
bkp=n
while n>0:
    t=n%10
    f=1
    while t>1:
       f=f*t
       t=t-1
    s=s+f
    n=n//10
if s==bkp:
    print("yes")
else:
    print("no")
'''
# strong num in a given range
'''
n1=int(input("enter a  starting number:"))
n2=int(input("enter a ending number:"))
while n1<=n2:
    s=0
    a=n1
    while a>0:
        t=a%10
        f=1
        while t>1:
            f=f*t
            t=t-1
        s=s+f
        a=a//10
    if s==n1:
        print(n1)
    n1=n1+1
'''
#amstrong number
'''
n=int(input("enter a num:"))
d_cnt=0
bkp=n
while n>0:
    n=n//10
    d_cnt=d_cnt+1
n=bkp
s=0
while n>0:
    t=n%10
    s=s+t**d_cnt
    n=n//10
if s==bkp:
    print("amstrong")
else:
    print("no")
'''
#amstrong in a given range
'''
n1=int(input("enter starting value:"))
n2=int(input("enter ending value:"))
while n1<=n2:
    d_cnt=0
    bkp=n1
    while n1>0:
        d_cnt=d_cnt+1
        n1=n1//10
    s=0
    n1=bkp
    while bkp>0:
        t=bkp%10
        s=s+t**d_cnt
        bkp=bkp//10
    if s==n1:
        print(n1)

    n1=n1+1
'''
#patterns
'''
rows=int(input("enter no. of rows:"))
i=rows
while i>=1:
    a_code=64
    r=chr(a_code+i)
    print(r*i,end='')
    print()
    i=i-1
'''

#num of pattern
'''
rows=int(input("enter a number:"))
i=1
while i<=rows:
    j=1
    while j<=i:
        print(j, end='')
        j=j+1
    print()
    i=i+1
'''
#reverse of above pattern
rows=int(input("enter no . of rows:"))
i=1
while i<=rows:
    j=1
    while j<=rows-i:
        print(j,end='')
        j=j+1
    print()
    i=i+1
    
    

    

    







































































	
