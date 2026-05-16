#diamond
'''
rows=int(input("enter no. of rows:"))
if rows%2==1:
    middlerow=(rows//2)+1
    i=1
    space=' '
    star='*'
    while i<=rows:
            if i<=middlerow:
                  no_space=space*(middlerow-i)
                  no_star=star*(2*i-1)
            else:
                  no_space=space*(i-middlerow)
                  no_star=star*(2*rows-2*i+1)
            print(no_space,no_star)
            i=i+1
else:
        print("enter odd no .of rows")
'''
#sand timer
'''
rows=int(input("enter no. of rows:"))
if rows%2==1:
    middlerow=(rows//2)+1
    i=1
    space=' '
    star='*'
    while i<=rows:
        if i<=middlerow:
            no_space=space*(i-1)
            no_star=star*(2*middlerow-2*i+1)
        else:
            no_space=space*(2*middlerow-i-1)
            no_star=star*(2*i-rows)
        print(no_space,no_star)
        i=i+1
else:
    print("enter odd no .of rows")
            
'''
#halo diamond
'''
rows=int(input("enter no .of rows:"))
space=' '
star='*'
middlerow=(rows//2)+1
i=1
while i<=rows:
    if i==1 or i==rows:
        print(space*abs(middlerow-i),star,sep='')
    elif i<=middlerow:
        print(space*(middlerow-i),star,space*(2*i-3),star,sep='')
    else:
        print(space*(i-middlerow),star,space*(2*rows-2*i-1),star,sep='')
    i=i+1
'''      
#halo square
'''
rows=int(input("enter no.of rows:"))
space=' '
star='*'
middlerow=(rows//2)+1
i=1
while i<=rows:
    if i==1 or i==rows:
        print(star*(rows+1),sep='')
    elif i<middlerow:
        print(star,space*(rows-1),star,sep='')
    elif i==middlerow:
        print(star*(rows-1),space,star,sep='')
    else:
        print(star,space*(rows-3),star,space,star,sep='')
        
    i=i+1
'''
#halo sand timer
'''
rows=int(input("enter no.of rows:"))
space=' '
star='*'
middlerow=(rows//2)+1
i=1
while i<=rows:
    if i==1 or i==rows:
        print(star*(rows),sep='')
    elif i<middlerow:
        print(space*(i-1),star,space*(rows-2*i),star,sep='')
    elif i==middlerow:
        print(space*(i-1),star,sep='')
    else:
        print(space*(rows-i),star,space*(2*i-2*middlerow-1),star,sep='')
    i=i+1
'''




































































