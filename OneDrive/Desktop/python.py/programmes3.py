
#Program to check whether a number is power of 2 or n
'''n=int(input('enter a number:'))
if n<=0:
    print('not a power of 2')
else:
    while n%2==0:
        n=n//2
    if n==1:
        print('power of two') 
    else:
        print('not a power of 2') 
#o/p:enter a number:32
#power of two'''
'''armstrongs numbers betwween 1 to 200'''
'''for n in range(1,201):
    temp=n
    sum=0
    while temp>0:
        digit=temp%10
        sum+=digit**3
        temp//=10
    if sum==n:
        print(n)   
#o/p:1
153  ''' 
'''gdc hcf of a number'''  
'''a=int(input('enter a number:')) 
b=int(input('enter a number:')) 
gcd=1
for i in range(1,min(a,b)+1):
    if a%i==0 and b%i==0:
        gcd=i  
print(gcd) 
#o/p:enter a number:13
#enter a number:23
1 '''
'''Write a program to check whether a number is automorphic number.
(Example: 25² = 625 → ends with 25)''' 
'''n=int(input('enter a number:'))
square=n*n
len1=len(str(n))
if square%(10**len1)==n:
    print('automorpic number')
else:
    print('not a automorphic numbrr')  
#o/p:enter a number:6
#automorpic number'''
'''check a programme to duck number atleast one zero in it 
not at first position'''    
n=input('enter a number:')  
if n[0]=='0':
    print('not a duck number')
elif '0' in n:
    print('duck number')    
else:
    print('not a duck number')  
#o/p:enter a number:120
#duck number      
    

