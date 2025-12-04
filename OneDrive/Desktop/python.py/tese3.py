'''function to find the largest  number'''
'''def largest(a,b,c):
    print(max(a,b,c))
a=int(input('enter a number'))   
b=int(input('enter a number'))
c=int(input('enter a number')) 
largest(a,b,c)
#o/p:enter a number12
#enter a number13
#enter a number14
#14'''
''' function to count upper case  letter in a string '''
'''def upper_case(n):
    count=0
    for i in n:
        if i.isupper():
            count+=1
    print('upper case words are:',count) 
n=input('enter a word:') 
upper_case(n) 
#o/p:enter a word:PaVaN kaLYan ReddY
#upper case words are: 7'''    
'''function to count even and odd in a list'''
'''def count_even_add(l):
    even=0
    odd=0
    for i in l:
        if i%2==0:
            even+=1
        else:
            odd+=1
    print('even number count is:',even) 
    print('odd number count is:',odd)  
l=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]
count_even_add(l)  
#o/p:even number count is: 9
#odd number count is: 10 '''          
'''function to calculate simpe interst'''
'''def cal_simp_inrtest(p,r,t):
    print('intest is:',(p*t*r)/100)
    print('total money is:',p+(p*t*r)/100)
p=10000
t=2
r=3
cal_simp_inrtest(p,r,t)  
#o/p:intest is: 600.0
#total money is: 10600.0 '''
'''function to count digits in a number'''
'''def count_digits(n):
    c=0
    while n > 0:
        c+=1
        n//=10
    print('number of digits is:',c)
n=int(input('enter a number:') )  
count_digits(n) 
#o/p:enter a number:123456
#number of digits is: 6 '''
'''function to perfect number''' 
def is_perfect(n):
    s = 0
    for i in range(1, n):
        if n % i == 0:
            s += i
    return s == n

print(is_perfect(6))
#o/p:True

