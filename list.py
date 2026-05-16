#fruit shop
'''
print('*'*10,"soumya Fruit shop",'*'*10)
L=['apple','banana','mango','grapes']

cart=[]
while True:
    print('*'*10,'Actions','*'*10)
    print('1.Add')
    print('2.remove')
    print('3.display')
    print('4.exit')
    ch=int(input("choose one option:"))
    if ch==1:
        fruit=input('which fruit do you want:')
        if fruit in L:
            if fruit in cart:
                print(fruit,"is already present in the cart")
                
            else:
                cart.append(fruit)
                print(fruit,'is added successfully')
        else:
            print(fruit,"is not available in shop")

    elif ch==2:
        fruit=input("ente which fruit do you remove:")
        if fruit in cart:
            cart.remove(fruit)
            print(fruit,'is removed succcessfully')
        else:
            print(fruit,'is not available')

    elif ch==3:
        print('*'*10,'CART','*'*10)
        for i in cart:
            print(i,end='')
        print()
        print('*'*26)
    elif ch==4:
        break
    else:
        print('choose correct option:')
'''
#for lopp
#reverse of a string
'''
s=input("enter a string:")
rev =s[::-1]
print(rev)
'''
#sum of 1 to 100 prime numbers
'''
sum=0
n=1
for i in range(1,101):
    cnt=0
    for d in range(1,n+1):
        if n%d==0:
            cnt=cnt+1
        d=d+1
    if cnt==2:
        sum=sum+n
    n=n+1
print(sum)
'''
#pattern
'''
rows=int(input("enter no . of rows:"))
space=' '
star='*'
for i in range(1,rows+1):
    print(space*(rows-i),star*(i))
'''
#pattern
'''
n=int(input("enter no. of rows:"))
space=' '
star='*'
for i in range(1,n+1):
    print(space*(n-i),star*(2*i-1))
'''
#max
'''
l=[1,5,29,34,56,10]
max=0
for i in l:
    if max<i:
        max=i
print(max)
'''
#common elements of two lists
'''
L1=[3,4,1,6,8,9]
L2=[7,55,1,4,0]
L3=[]
for i in L1:
    for j in L2:
        if i==j:
            L3.append(i)
print(L3)
'''
#sum of prime numbers
'''
x=[1,2,3,4,5,6,7,8,9]
s=0
for i in x:
    
    cnt=0
    for d in range(1,i+1):
        if i%d==0:
            cnt=cnt+1
    if cnt==2:
        s=s+i
print(s)
'''
#fizzbuzz
'''
n=1
while n<=100:
    if n%3==0 and n%5==0:
        print(n,'FIZZBUZZ')
    elif n%3==0:
        print(n,'FIZZ')
    elif n%5==0:
        print(n,'BUZZ')
    else:
        print(n,'no')
    
    n=n+1
'''

    

            

















 
        
    
