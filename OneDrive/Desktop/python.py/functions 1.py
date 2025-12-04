'''neon number using function'''
'''def check_neon(n):
   s=n*n
   sum=0
   while s>0:
      digit=s%10
      sum+=digit
      s//=10
   if sum==n:
    print('it is a neon number') 
   else:
    print('it ia a not neon number')  
n=int(input('enter a number:')) 
check_neon(n)'''
#o/p:enter a number:9
#it is a neon number
'''perfect number using functions'''
'''def check_perfect(n):
    sum=0
    for i in range(1,n):
        if n%i==0:
            sum+=i
    if sum==n:
        print('perfect number')        
    else:
        print('not a perfect  number')
n=int(input('enter a number:'))
check_perfect(n)
#o/p:enter a number:6
#perfect number'''
'''primr number using function'''
'''def check_prime(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
           count+=1
    if count==2:
        print('prime number')       
    else:
        print('not a prime number')  
n=int(input('enter a number:'))
check_prime(n)
#o/penter a number:5
#prime number'''
'''fibanocci series using function'''
'''def check_fiboseries(n):
    a,b=0,1
    for i in range(n):
        print(a,end=' ')
        a,b=b,a+b
n=int(input('enter a number:'))    
check_fiboseries(n) 
#o/p:enter a number:5
#0 1 1 2 3  '''  

'''armstrong number using function'''
'''def check_armstrong(n):
    temp=n
    sum=0
    while temp>0:
        digit=temp%10
        sum+=digit**3
        temp//=10
    if  sum==n :
        print('armstrong number')
    else:
        print('not a armstrong number')  
n=int(input('enter a number:'))   
check_armstrong(n)  
#o/p:enter a number:153
#armstrong number'''  
'''harshad number'''  
def check_harshad(n):
    temp=n
    sum=0
    while temp>0:
        digit=temp%10
        sum+=digit
        temp//=10
    if n%sum==0:
        print('harshad number')  
    else:
        print('not a harshad number')      
n=int(input('enter a number:'))  
check_harshad(n)
#o/p:enter a number:18
#harshad number      