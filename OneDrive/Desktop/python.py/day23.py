'''choclolate wrapping problem'''
'''def total_choc(money,cost,wrap_req):
    chocolates=money//cost
    wrappers=chocolates
    while wrappers>=wrap_req:
        new_choc=wrappers//wrap_req
        chocolates+=new_choc
        wrappers=wrappers%wrap_req+new_choc
    return chocolates
money=int(input('enter a money:'))
cost=int(input('enter a cost:'))    
wrap_req=int(input('enter a number:'))
print(total_choc(money,cost,wrap_req))
#o/p:enter a money:15
#enter a cost:1
#enter a number:3
#2'''
'''reverse the entire string INCLUDING spaces, but the 
spaces must stay in their original positions.
Your example:

s='iam a python lan'
ss=''
for i in range(len(s)-1,-1,-1):
    if s[i]!=" ":
        ss+=s[i]
res=''   
j=0
for i in range(len(s)) :
    if s[i] !=' ' :
        res+=ss[j] 
        j+=1
    else:
        res+=' '    
print(res)         
#o/p:nal n ohtypa mai'''
'''anti diogonal elemnets'''
def antiDiagonal(matrix):
    n = len(matrix)
    result = []

    for i in range(n):
        j = n - 1 - i   
        result.append(matrix[i][j])

    return result
n = int(input("Enter matrix size N: "))

matrix = []
print("Enter matrix row by row:")

for _ in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
result = antiDiagonal(matrix)
print("Anti-diagonal elements:", result)
#o/p:Enter matrix size N: 3
#Enter matrix row by row:
##1 2 3
##1 2 3
#4 5 6
#Anti-diagonal elements: [3, 2, 4]


