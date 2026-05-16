'''a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=a+b
print("sum of two numbers:",c)
'''
'''n=int(input("enter a number:"))
d_cnt=0
while n>0:
    n=n//10
    d_cnt=d_cnt+1
print("digits of a given number is:",d_cnt)
'''
'''
n=int(input("enter a number:"))
d=1
cnt=0
while d<=n:
    if n%d==0:
        cnt=cnt+1
    d=d+1
if cnt==2:
    print("prime number")
else:
    print("not a prime number")
'''
'''
s=int(input("enter the starting num:"))#2
n=int(input("enter the second number:"))#5
while s<=n:
  d=1
  cnt=0
  while d<=s:#3<=2
      if s%d==0:#
            cnt=cnt+1#2
      d=d+1
  if cnt==2:
         print(s)
  s=s+1
'''
'''
n1=int(input("enter a number:"))
n2=int(input("enter another number:"))
if n1<n2:
    small=n1
else:
    small=n2
d=small
while small>=2:
    if n1%d==0 and n2%d==0:
        print("GCD",d)
        break
    d=d-1
else:
    print("no GCD")
'''
'''
n=int(input("enter a number:"))
if n%2==0:
    print(n,"is even number")
else:
    print(n,"is odd number")


'''

'''
a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
d=int(input("enter fourth number:"))
if a<=b or a<=c or a<=d:
  print(a,"is smallest")
elif b<=a or b<=c or b<=d:
  print(b,"is smallest")
elif c<=a or c<=b or c<=d:
  print(c,"is smallest")
else:
  print(d,"d is smallest")
'''


'''
import random
fix=random.randint(1,10)
i=1
while i<=3:
  guess=int(input("guess a number:"))
  if guess==fix:
    print("you won the game")
    break
  else:
    print("wrong guess")
    i=i+1
else:
  print("you lost the game")
'''
'''
state='stop'
while True:
  print('1.start')
  print('2.stop')
  print('3.exit')
  ch=int(input("choose an option:"))
  if ch==1:
    if state=='stop':
      print("Car is started")
      state='start'
    else:
      print("car is already started")
  if ch==2:
    if state=='start':
      print("car is stoped")
      state='stop'
    else:
      print("car is already stoped")
  elif ch==3:
    print("exit")
else:
  print("enter correct option")
'''
'''
n=int(input("enter a number:"))
a=0
b=1
while True:
  c=a+b
  if c==n:
    print("Yes its is in fibanocii series")
    break
  if c>n:
    print("No it is not in fibanocii series")
    break
    print(c)
  a=b
  b=c
'''



rows=int(input("enter a number of rows:"))
space=' '
star="*"
i=1
while i<=rows:
  print(star*(2*rows-i),space*(rows-i))
  i=i-1 
    
    
































































     








































