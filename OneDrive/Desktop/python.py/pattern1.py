''' right arrow'''
'''n=4
for i in range(1,n):
    for j in range(i):
        print('*', end=' ')
    print() 
for i in range(n,0,-1):
    for j in range(i):
        print('*',end=' ')
    print() 
#o/p:
# * 
* * 
* * * 
* * * * 
* * * 
* * 
*   '''
'''left arrow''' 
'''n=4
for i in range(1,n):
    for j in range(n-i) :
        print(' ',end=' ')
    for j in range (i):
        print('*',end= ' ')
    print() 
for i in range(n,0,-1) :
    for j in range(n-i):
        print(' ',end=' ')
    for j in range(i):
        print('*',end=' ')
    print()  
    #o/p:     * 
    * *
  * * *
* * * *
  * * *
    * *
      *'''
''' sandle glass ''' 
'''n=4
for i in range (n,1,-1) :
    for j in range (n-i):
        print(' ',end=' ') 
    for j in range(i) :
         print('*',end=' ')  
    print()
for i  in range (1,n+1) :
    for j in range(n-i) :
        print(' ',end=' ')
    for j in range (i):
        print('*',end=' ')      
    print()
                     
 2/python.exe c:/Users/karun/OneDrive/Desktop/python.py/pattern1.py
* * * * 
  * * * 
    * * 
      * 
*  * * 
* * * *  '''   
'''butter fly''' 

n=4
for i in range(1,n):  
     #left aligned triangle
     for j in range(i):  
         if j==i-1 and i==n-1:
             print(" *",end=" ")
         else:
             print("*",end=" ")
        
     #left aligned triangle spaces
     for j in range(n-i-1):
         print(" ",end=" ")
        
     #right aligned triangle spaces
     for j in range(n-i-1):
         print(" ",end=" ")
        
     #right aligned triangle
     for j in range(i):
         if i==n-1 and j==0:
             print("",end=" ")
         else:
            
             print("*",end=" ")
     print()
    
for i in range(n-2,0,-1):
     for j in range(i):
         print("*",end=" ")
     for j in range(n-i-1):
         print(" ",end=" ")

     for j in range(n-i-1):
         print(" ",end=" ")
     for j in range(i):
         print("*",end=" ")
     print()  
#*         *
#* *     * * 
#* *  *  * *
#* *     * *
#*         * 