'''continous number triangle'''
'''n=int(input('enter a number:'))
s=1
for i in range(1,n+1):
    for j in range(i):
        print(s,end=' ')
        s+=1    
    print()  
#enter a number:5
#1 
#2 3
#4 5 6
#7 8 9 10
#11 12 13 14 15'''
'''reverse row number tringle'''     
'''n=int(input('enter a number:')) 
for i in range(1,n+1):
    for j in range(i,0,-1):
        print(j,end=' ')
    print()  
#enter a number:5
#1 
#2 1
#3 2 1
#4 3 2 1
#5 4 3 2 1'''
'''inverted number triangle'''   
'''n = int(input("Enter a number: "))

for i in range(n):
    for j in range(n - i,0,-1):
        print(j, end=' ')
    print()
    
#o/p:Enter a number: 5
#5 4 3 2 1 
#4 3 2 1
#3 2 1
#2 1
#1'''
'''right aligned number trainle'''
'''n=int(input('enter a number:'))
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end=' ')
    for j in range(1,i+1):
        print(j,end=' ') 
    print()
#o/p:enter a number:5
#        1 
#      1 2
#    1 2 3
#   1 2 3 4
# 1 2 3 4 5  '''  
'''pyramid number patterns'''  
n=int(input('enter a number:'))
for i in range(1,n+1):
    for j in range(n-i):
        print(' ',end=' ')
    for j in range(1,i+1):
        print(j,end=' ')
    for j in range(i-1,0,-1):
        print(j,end=' ')
    print()   
#o/p:enter a number:5
#        1 
#      1 2 1
#    1 2 3 2 1
#  1 2 3 4 3 2 1
#1 2 3 4 5 4 3 2 1           

