veg=['tomato','brinjal','cabbage','drumsticks']
quantity=[30,40,20,10]
cp=[20,50,30,100]
sp=[30,60,50,120]
profit = []
cnt=0
add_veg=[]
add_qty=[]
add_price=[]
profit_cal = []
while True:
        ch=int(input("who are you(1(owner)/2(customer)):"))
            
        if ch==1:
                        username=input("enter your username:")
                        password=int(input("enter password:"))
                        if username=='sandhya123' and password==2233:
                            print("login")
                            while True:
                                print('*'*10,'actions','*'*10)
                                print('1.view')
                                print('2.add')
                                print('3.remove')
                                print('4.modify')
                                print('5.revenue')
                                print('6.exit')
                                op=int(input("select one option:"))
                                if op==1:
                                    print('veg:',end='    ')
                                    for i in veg:
                                        print(i,end='    ')
                                    print()
                                    print('quantity:',end='   ')
                                    for j in quantity:
                                        print(j,end='         ')         
                                    print()
                                    print('cp:',end='        ')
                                    for k in cp:
                                        print(k,end='          ')
                                    print()
                                    print('sp:',end='       ')
                                    for l in sp:
                                        print(l,end='          ')
                                    print()
                                    #print(' veg ',' quantity ',' cp  ',' sp  ')
                                    #for a,b,c,d in zip(veg,quantity,cp,sp):
                                        #print(a,'-->',b,'-->',c,'-->',d)
                                    
                                elif op==2:
                                    v=input("enter which vegetable do you want to add:")
                                    if v in veg:
                                        print(v,"is already available")
                                        
                                    else:
                                            veg.append(v)
                                            print(v,'added successfully')
                                            q=int(input("enter quantity of the added vegtable:"))
                                            idx=veg.index(v)
                                            quantity.append(q)
                                            cpv=int(input('enter costprice of added vegetable:'))
                                            idx=veg.index(v)
                                            cp.append(cpv)
                                            spv=int(input('enter sellimgprice of added item:'))
                                            idx=veg.index(v)
                                            sp.append(spv)
                                elif op==3:
                                    v=input("enter which vegetable do you want to remove:")
                                    if v in veg:
                                        idx = veg.index(v)
                                        veg.remove(veg[idx])
                                        quantity.remove(quantity[idx])
                                        cp.remove(cp[idx])
                                        sp.remove(sp[idx])
                                elif op==4:
                                        mv=input('enter which vegetable do want to modify:')
                                        
                                        #idx=veg.index(mv)
                                        if mv in veg:
                                                idx=veg.index(mv)
                                                veg[idx]=mv
                                                mq=int(input('enter how much quantiy you want to modify:'))
                                                quantity[idx]=mq
                                                mcp=int(input('enter how much cp you want to change per kg:'))
                                                cp[idx]=mcp
                                                msp=int(input('enter how much sp you want to change per kg:'))
                                                sp[idx]=msp
                                        else:
                                                print(mv,'is not available in list')
                                                
                                        
                                        
                                elif op==5:
                                    rv=input('enter the vegetable to know profit :')
                                    
                                    if rv in veg:
                                               idx=veg.index(rv)
                                               profit=sp[idx]-cp[idx]
                                               profit_rv=profit*quantity[idx]
                                               print(profit_rv,'rs is profit for  all kgs ',rv)
                                              # total_profit=0
                                               #for i in  profit_cal:
                                                 #      total_profit=total_profit+i
                                              # print('total_profit=',total_profit)
                                               

                                               
                                               
                                               
                                       
                                        
                                        
                                    else:
                                        print(v,'is not available')
                                elif op==6:
                                        break
                                    
                                    
                                

                        else:
                            print("enter correctly")
                            
                            
        elif ch==2:
                cnt=cnt+1
                cust_name=input("your name please:")
                mobile=input("enter your mobile:")
                #mb=str(mobile)
                if  mobile.isdigit() and len(mobile)==10:
                        print("please continue")
                        print(' veg ',' quantity ',' cp  ',' sp  ')
                        for a,b,c,d in zip(veg,quantity,cp,sp):
                                print(a,'-->',b,'-->',c,'-->',d)
                                #add_veg=[]
                        #add_qty=[]
                        #add_price=[]
                        #profit_cal = []
                        while True:
                                print('*'*10,'actions','*'*10)
                                print('1.Show Cart')
                                print('2.add to cart')
                                print('3.remove from cart')
                                print('4.modify the cart')
                                print('5.bill')
                                op=int(input('select one option:'))
                                if op==1:
                                        
                                

                                        print(' veg ',' quantity ',' sp  ')
                                        for a,b,c, in zip(add_veg,add_qty,add_price):
                                                   print(a,'-->',b,'-->',c)
                                            
               
                                
                                elif op==2:
                                        veg1=input("enter which vegetable do you want to buy:")
                                        if veg1 in veg:
                                                 print('go ahead')
                                        else:
                                                 print('out of stack')
                                                 break
                                        if veg1 in add_veg:
                                                 print(veg1,'is already available in cart:')
                                        else:
                                                 
                                                 qty1=int(input('how many kgs do you want:'))
                                                 idx=veg.index(veg1)
                                                 
                                                 
                                                 
                                                 if qty1<=quantity[idx]:
                                                         add_veg.append(veg1)
                                                         add_qty.append(qty1)
                                                         price1=qty1*sp[idx]
                                                         print('price=',price1)
                                                         add_price.append(price1)
                                                         
                                                         c_price=qty1*cp[idx]
                                                         profit1=price1-c_price
                                                         #print('profit=',profit1)
                                                         
                                                         profit_cal.append(profit1)
                                
                                
                                         
                                elif op==3:
                                         veg1=input('enter which veg u want to remove:')
                                         if veg1 in add_veg:
                                                     qty1=int(input('enter how much quantity you want to remove:'))
                                                     idx=add_veg.index(veg1)
                                                     if qty1<=add_qty[idx]:
                                                             add_qty[idx] -= qty1
                                                             if add_qty[idx] == 0:
                                                                add_veg.pop(idx)  # Remove the vegetable from the list
                                                                add_qty.pop(idx)  # Remove the corresponding quantity
                                                                add_price.pop(idx)  # Remove the corresponding price
                                                                print(f'{veg1} has been completely removed.')
                                                             else:
                                                                print(f'{qty1} units of {veg1} removed. Remaining quantity: {add_qty[idx]}')
                                                     else:
                                                            print('Error: You cannot remove more than the available quantity.')
                                         else:
                                                print(f'{veg1} not found in the list.')
                                                
                                elif op==4:
                                        mveg1=input('enter which veg do you want to modify:')
                                        idx=add_veg.index(mveg1)
                                       
                                        if mveg1 in add_veg:
                                               
                                               print('1.add quantity')
                                               print('2.remove quantity')
                                               ch=int(input('choose one option:'))
                                               if ch==1:
                                                       mqty1=float(input('enter how much quantity do  u want to add:')) 
                                                       add_qty[idx]=add_qty[idx]+mqty1
                                                       mqty1_idx=veg.index(mveg1)
                                                       add_price[idx]=add_price[idx]+(mqty1*sp[mqty1_idx])
                                               elif ch==2:
                                                    mqty1=float(input('enter how much quantity you remove:'))
                                                
                                                    add_qty[idx]=add_qty[idx]-mqty1
                                                    mqty1_idx=veg.index(mveg1)
                                                    add_price[idx]=add_price[idx]-(mqty1*sp[mqty1_idx])
                                            
                                               else:
                                                       print(mveg1,'is not available')
                                        else:
                                                print(mveg1,'not in the list')
                                elif op==5:
                                        total_bill=0
                                        for i in add_price:
                                                total_bill=total_bill+i
                                        print('total bill is=',total_bill)
                                        break               
                                
                                                     

                        
                                                  
                
                        
                else:
                        print('enter 10 digits only')
        c=input('Do you want to continue:yes/no:')
        if c=='no':
                print('total number of customers visited =',cnt)
            
                break
        
                               
                                                 

                 
                                                 

                        
                                                
                                                
                                       
