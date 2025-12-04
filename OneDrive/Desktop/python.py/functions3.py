'''list uppercase'''
'''l=list(map(str,input('enter a list:').split()))
for i in l:
    if i[0].isupper() and i[-1].isupper():
        print(i)
#o/p:enter a list:Enter a list: AppleA bananaB Catc DOGD manM
#AppleA
#DOGD '''
'''mobile number validation'''   
'''n=input('enter a number:')  
if n[0]=='7':
        print('airtel') 
elif n[0]=='6':
        print('jio')
elif n[0]=='9':
        print('idea')
elif n[0]=='8':
        print('bsnl') 
else:
 print('not valid')  
if len(n)==10:
    print('valid')   
else:
    print('not valid')  
#o/p:enter a number:7893236652
#airtel
#valid'''
'''star pyramid'''
'''n = 5
for i in range(1,n+1):
    print(" "*(n-i) + "* "*i)'''
'''Check if a string is Balanced (equal vowels)'''
'''s=input('enter a string:')
b=input('enter a string:')
vowels='aeiouAEIUO'
s1=0
b1=0
for i in s:
    if i in vowels:
        s1+=1
for j in b:
    if j in vowels:
        b1+=1
if s1==b1:
    print('equal vowels ')
else:
    print('not equal vowels')  
#o/p:enter a string:pavan kalyan reddy
#enter a string:himanshi reddy
#not equal vowels'''
'''Remove duplicates'''  
'''l= [1,2,3,2,4,1,5,1,2,3,4,5,6,7,8,9,1,2,3,4,5,6,7,8]  
res=[]
for i in l:
    if i not in res:
        res.append(i)
print(res) 
#o/p:[1, 2, 3, 4, 5, 6, 7, 8, 9] '''
'''FizzBuzz logic
Print numbers 1–50:
If number divisible by 3 → print Fizz
If divisible by 5 → print Buzz
If divisible by both 3 & 5 → print FizzBuzz
Else print number'''  
'''n=50
for i in range(1,n+1):
    if i%3==0:
        print('fizz', end=',')
    elif i%5==0:
        print('buzz',end=',') 
    elif   i%3==0 and  i%5==0:
        print('fizzbuzz',end=',') 
    else:
        print(i,end=',')
print()  
#o/p:  1,2,fizz,4,buzz,fizz,7,8,fizz,buzz,11,fizz,13,14,fizz,
# 16,17,fizz,19,buzz,fizz,22,23,fizz,buzz,26,fizz,28,29,fizz,
# 31,32,fizz,34,buzz,fizz,37,38,fizz,buzz,41,fizz,43,44,fizz
# ,46,47,fizz,49,buzz,  '''
'''Count words without using split()'''
s=input('enter a string:')
count=0
for i in s:
    if i==' ':
        count+=1
print(count+1)  
#o/p:enter a string:pavan kalyan reddy
3
'''      






    



