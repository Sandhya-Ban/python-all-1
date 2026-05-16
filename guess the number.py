

import random
fix=random.randint(1,4)
i=1
while i<=3:
    guess=int(input("enter a number:"))
    if guess==fix:
       print("you won the game")
       break
    else:
       print("wrong guess")
    i=i+1
else:
    print("you lost the game")
    
