

#Python

x=[3,4,7,9,2,4,11]
for i in range(len(x)):
    for j in range(i+1,len(x)):
        if x[i]>x[j]:
            x[i],x[j]=x[j],x[i]
print(x[-2])


'''
#Mysql

#1 Difference between DELETE,TRUNCATE,DROP

#DELETE
Delete is used to delete a particular column form a table
EX:
    delete from employees where id=1;

#TRUNCATE
 Truncate is used to delete all the column form a table

 EX: truncate table employees;

 #DROP

  Drop is used to delete the entire  table including rows also

  EX:drop table Employees

#2 Difference between inner join and left join


  Basically join is used to combine 2 or more tables based on the common column

  #Inner Join
  Inner join can extract the  matched feilds from both tables based on the common column


  EX: I Have 2 tables customer and order   and here i have column filed customer id

     select c.name,o.name from customer c inner join order o
     on(custId=custno);


     So here based on customer id it will display customer name and order name from both table
      
  #Left Join
        Left join is used to extract the all the feilds from left side table and only matche dfeilds from right side table
         
        select o.id , o.name from customer c left join order o
        on(custId=custno)
        
#Find duplicates in a table
        create table product (pid int,pname varchar(20),category varchar(20));
        select*from product;
        insert into product values(1,'shirt','kids'),(2,'shirt','kids'),(3,'mobile','adult'),(4,'tabs','adult');
        select*from product p1 join product p2 on(p1.pid<>p2.pid and p1.pname=p2.pname and p2.category=p2.category);


# Deleting Duplicate record but keeping one
        create table product (pid int,pname varchar(20),category varchar(20));
        select*from product;
        insert into product values(1,'shirt','kids'),(2,'shirt','kids'),(3,'mobile','adult'),(4,'tabs','adult');
        delete from product where id=1

# Swaping of two columns data 
'''




















