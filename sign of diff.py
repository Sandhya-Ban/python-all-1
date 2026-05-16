
#prime factors
'''
n=int(input("enter a num:"))
i=1
while i<=n:
    if i%2==0:
        print(i)
    i=i+1
'''
'''
def isprime(i):
    for j in range(2,(i//2)+1):
        if i%j==0:
           return False
    else:
            return True
    
def div(n):
    x=[]
    for i in range(2,n+1):
        if n%i==0:
            x.append(i)
    for i in x:
            if isprime(i)==True:
                print(i)
            

div(10)
'''
#decimal to binary
'''
n=12
x=''
while n>0:
    k=n%2
    x=x+str(k)
    n=n//2
print(x)
'''





























    
