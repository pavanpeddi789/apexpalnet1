'''product of digits'''
'''n=int(input('enter a number:'))
p=1
while n>0:
    digit=n%10
    p*=digit
    n//=10
print(p)'''    
'''table'''
'''n=int(input('enter a number:'))
i=1
while i<=n:
    print("\ntable of i",i)
    j=1
    while j<=10:
        print(i,"x",j,"=",i*j)
        j+=1
    i+=1 ''' 
'''strong password'''  
'''n=input('enter a password:') 
u_c=False
l_c=False
d_c=False
s_c=False
for i in n:
    a_v=ord(i) 
    if 65<=a_v<=90:
        u_c=True
    elif 97<=a_v<=122:
        l_c=True
    elif 48<=a_v<=57:
        d_c=True
    else:
        s_c=True
if len(n)>=8 and u_c and l_c and d_c and s_c :
    print('strong password')
else:
    print('weak password') '''
'''matrix sum'''
'''n=int(input('enter a matrix size:'))
matrix=[]
print('enter a matrix elemnts')
for i in range (n):
    row=list(map(int,input().split()))
    matrix.append(row)
d_s=0
a_ds=0

for i in range(n):
    d_s+=matrix[i][i] 
    a_ds+=matrix[i] [n-1-i] 
print('diogonal_sumis:',d_s) 
print('antidiogonal_sum',a_ds)'''    
'''print k pattern'''
n = int(input('Enter a number: '))

for i in range(n):
    for j in range(n):
        if j == 0 or j == n - i - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()




              


     







            