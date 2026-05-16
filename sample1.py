#sum of digits
'''
n=int(input('enter a number:'))
s=0
for i in range(1,n+1):
    t=n%10
    s=s+t
    n=n//10
print(s)
'''
#perfect num or not
'''
n=int(input('enter a number:'))
s=0
for d in range(1,n):
    if n%d==0:
        s=s+d
    d=d+1
if s==n:
    print('perfect  number')
else:
    print('not perfect')
'''

#sum of first odd numbers
'''
n=int(input('enter a nth number:'))
s=0
cnt=0
for i in range(1,n*2+1):
    if i%2==1:
        s=s+i
        cnt=cnt+1
        if cnt==n:
            print(s)
'''
#all divisors of given num
'''
n=int(input('enter a num:'))
for i in range(1,n+1):
    if n%i==0:
        print(i)
'''
#count the digit

n=int(input('enter a number:'))
l=[]
while n>0:
    t=n%10
    l.append(t)
    n=n//10
print(l)
d=int(input('enter a digit:'))
cnt=0
for i in l:
    if i==d:
        cnt=cnt+1
print(cnt)

#strong for loop
'''
n=int(input('enter a number:'))
s=0
bkp=n
while n>0:
            t=n%10
            f=1
            for t in range(1,t+1):
                    f=f*t
                    t=t-1
            s=s+f
            n=n//10
if s==bkp:
    print('strong')
else:
    print('no')
'''
#reverse of  num
'''
n=int(input('enter a number:'))
rev=0
while n>0:
    t=n%10
    rev=rev*10+t
    
    n=n//10
    
print(rev)
'''
#max num
'''
n=int(input('enter num:'))
s=str(n)
L=list(s)
max=0
for i in L:
    if str(max)>i:
        max=i
print(i)
'''
    
    
    
    
              
              
              
    
    
    
    
    













































    

        
    
        
        
        

    
