'''wap to internal code for min()'''
'''def check_min(l):
    small=l[0]
    for i in l:
        if i<small:
            small=i
    return small
l=list(map(int,input('enter a list:').split()))
print(check_min(l))
#o/p:enter a list:23 43 12 67 45 10 9 3 2 1 0
#0'''
'''wap to check internal code of check()'''
'''def check_count(l):
    tar=0
    c=0
    for i in l:
        if i==tar:
            c+=1
    return c
l=list(map(int,input('enter a list:').split()))
print(check_count(l))
#o/p:enter a list:1 2 0 0 9 8 7 6 5 4 7 8 0 0 0 0 0 9 8 7 6 5 4 3 
#7'''
'''wap to internal code for copy()'''
'''def my_copy(l):
    l1=[]
    for i in l:
        l1.append(i)
    return l1
l=list(map(int,input('enter a list:').split()))
print(my_copy(l))
#o/p:enter a list:9 8 7 6 5
#[9, 8, 7, 6, 5]'''
'''wap to check internal code for length()'''
'''def length_check(l):
    len=0
    for elements in l:
        len+=1
    return len

print(length_check(l))
#o/p:enter a list:1 2 3 4 5 6 7 8 9 0 9 8 7 6 5 4 3 2
#18'''
'''wap to check intternal code for all()'''
def my_all(l):
    for i in l:
        if not i:
            return False
    return True
l=list(map(int,input('enter a list:').split()))
print(my_all(l))


    
    
    
    
     

        


        
