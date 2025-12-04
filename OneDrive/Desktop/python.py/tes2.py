'''product opf digits'''
'''n=int(input('enter a number:'))
pdt=1
while n>0:
    digit=n%10
    pdt*=digit
    n//=10
print('product of digits is:',pdt)  
#o/p:enter a number:123
#product of digits is: 6 ''' 
'''k pattern'''
'''n=int(input('enter a number:'))
for i in range(n,0,-1):
    for j in range(1,n+1):
        if j==1 or   i==j:
            print('*',end='')
        else:
            print(' ',end=' ')
    print()
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==1 or  i==j:
            print('*',end='')
        else:
            print(' ',end=' ')
    print()'''
'''check strong password'''
'''n=input('enter a password:')
u_c=False
l_c=False
d_c=False
s_c=False

for i in n:
    if 65<=ord(i)<=90:
        u_c=True
    elif 97<=ord(i) <=122:
        l_c=True
    elif 48<=ord(i) <=57:
        d_c=True
    else:
        s_c=True
if len(n)>=8 and u_c and l_c and d_c and s_c :
    print('strong password')   
else:
    print('weak password')  
#o/p:enter a password:Pavan@123
#strong password '''
'''nmultiplication table''' 
'''n=int(input('enter a number:'))
for i in range(1,n+1):
    for j in range(1,11):
        print(i,"x",j,"=",i*j)
    print() ''' 
#o/p:1 x 1 = 1
#1 x 2 = 2
#1 x 3 = 3
#1 x 4 = 4
#1 x 5 = 5
#1 x 6 = 6
#1 x 7 = 7
#1 x 8 = 8
#1 x 9 = 9
#1 x 10 = 10

#2 x 1 = 2
#2 x 2 = 4
#2 x 3 = 6
#2 x 4 = 8
#2 x 5 = 10
#2 x 6 = 12
#2 x 7 = 14
#2 x 8 = 16
#2 x 9 = 18
#2 x 10 = 20

#3 x 1 = 3
#3 x 2 = 6
#3 x 3 = 9
#3 x 4 = 12
#3 x 5 = 15
#3 x 6 = 18
#3 x 7 = 21
#3 x 8 = 24
#3 x 9 = 27
#3 x 10 = 30   
'''sum of diogonal and anti diogonal elements in matrice'''    
n = 3
m = [[1, 2, 3],
    [1, 2, 3],
    [1, 2, 3]]
res = 0
for i in range(n):
    for j in range(n):
        print(m[i][j], end=' ')
        if i == j or j == n-i-1:
            res += m[i][j]
    print()

print("Diagonal of matrix is:", res)
#o/p
# 1 2 3 
# 1 2 3
# 1 2 3
#Diagonal of matrix is: 10      



