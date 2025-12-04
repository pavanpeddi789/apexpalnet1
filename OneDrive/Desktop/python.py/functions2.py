'''def sumof_two(a,b):
    print("sum of two numbers is:",a+b)
a=int(input("enter a  1stnumber:"))
b=int(input('enter a 2nd number')) 
sumof_two(a,b) 
#o/p:enter a  1stnumber:12
#enter a 2nd number12
#sum of two numbers is: 24 ''' 
'''check whter a number is odd or not'''
'''def evenodd_check(n):
    if n%2==0:
        print('even number')
    else:
        print('odd number')  
n=int(input('enter  a number'))   
evenodd_check(n) 
#o/p:enter  a number12
#even number  '''   
'''factorail  count of numbers'''
'''def fact_count(n):

    count=0
    for i in range(1,n+1):
        if n%i==0:
            count+=1
    print(count)
n=int(input('enter a num:'))
fact_count(n)
#o/p:enter a num:12
#6'''
'''factorail of number'''
'''def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    return fact
n=int(input('enter a number:'))    
print(factorial(n))
#o/p:enter a number:5
120'''
'''check prime'''
'''def check_prime(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count+=1
    if count==2:
        print('prime')    
    else:
        print('not a prime')  
n=int(input('enter a number:')) 
check_prime(n)  
#o/p:enter a number:23
#prime'''
'''reverse a string'''
'''def rev_string(s):
    rev=" "
    for i in s:
        rev=i+rev
    print(rev)  
s=input('enter a string:') 
rev_string(s)  
#o/P;enter a string:pavan
#navap '''   
'''count vowels in string'''
'''def vowel_count(s):
    vowels='aeiouAEIOU'
    count=0
    for i in s:
        if i in vowels:
            count+=1
    print('vowel count is:',count)        
s=input('enter a string:')
vowel_count(s)
#o/p:enter a string:pavan kalyan reddy
v#owel count is: 5'''
''' fibanocci series'''
'''def fibanocci_series(n):
    a,b=0,1
    for i in range(n):
        print(a,end=' , ' )
        a,b=b,b+a
n=int(input('enter a number:')) 
fibanocci_series(n)     
#o/P;enter a number:5
0 , 1 , 1 , 2 , 3 , '''
'''sum of numbers''' 
'''def sumof_n(n) :
    sum=0
    for i in range(1,n+1):
        sum+=i
    print(sum)
n=int(input('enter a number:'))
sumof_n(n) 
#o/p:enter a number:12
78  '''
'''sum of digits'''  
'''def sumof_digits(n)  :
    sum=0
    while  n>0:
        digit=n%10
        sum+=digit
        n//=10
    print('sum of digits is:',sum)
n=int(input('enter a number:')) 
sumof_digits(n)  
#o/p:enter a number:234
#sum of digits is: 9 '''
'''palindrome string check''' 
'''def palindrome_check(s):
    rev=''
    for i in s:
        rev=i+rev
    if rev==s:
        print('palindrome')  
    else:
        print('not a palindrome') 
s=input('enter a string:')  
palindrome_check(s) 
#o/p:enter a string:racecar
#palindrome '''
'''max number in a list'''  
def max_list(l):
    max=l[0]
    for i in l:
        if i>l[0]:
            max=i
    print('maximum value of a list is:',max)
l=[10,20,30,40] 
max_list(l) 
#o/p:maximum value of a list is: 40      

       


           



