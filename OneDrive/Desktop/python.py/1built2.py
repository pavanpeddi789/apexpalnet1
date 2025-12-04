'''wap to print true if any elemnt is truth (or)
any() internal code'''
'''def any_check(l):
    for i in l:
        if bool(i):
            return True
        return False
l=list(map(int,input('enter a listL:').split()))  
print(any_check(l))  
#o/penter a listL:1 2 3 4 5
#True'''
'''wap to print reverse alist (or)
revrse internal code'''
'''def rev_check(l):

    li=l[ : : -1]
    return li
l=list(map(int,input('enter a listL:').split()))  
print(rev_check(l))
#enter a listL:1 2 3 4 5
#[5, 4, 3, 2, 1]'''
'''wap to largest elemnt in list'''
'''def lar_check(l):
    s=l[0]
    for i in l:
        if i>s:
            s=i
    return s
l=list(map(int,input('enter a listL:').split()))    
print(lar_check(l))
#o/p:enter a listL:11 22 34 56
#56'''
'''wap second largest number in range'''
'''l=list(map(int,input('enter a listL:').split()))  
largest=max(l)
l.remove(largest)
second_largest=max(l)
print(second_largest)
#o/p:enter a listL:11 22 33 4 45
#33'''
'''Sort a list in ascending order using sorted()'''
'''l=list(map(int,input('enter a listL:').split()))
l.sort()
print(l)
#o/penter a listL:11 45 23 565 76
#[11, 23, 45, 76, 565]'''
'''Sort the list in descending order'''
'''l=list(map(int,input('enter a listL:').split()))
l.sort(reverse=True)
print(l)
#o/p:enter a listL:23 11 45 65 78 98 09 87 65 54 34 
#[98, 87, 78, 65, 65, 54, 45, 34, 23, 11, 9]'''
'''Count how many times a value appears → count()'''
'''l=list(map(int,input('enter a listL:').split()))
print(l.count(3))
#o/p:enter a listL:3 3 4 3 4 5 6 7 6 5 33 3 3 4 5 6
#5'''
'''Find the index of a value → index()'''
'''l=list(map(int,input('enter a listL:').split()))
print(l.index(3))
#o/p:enter a listL:1 2 3 4 5
#2'''
'''Reverse a list using reverse()'''
l = [1,2,3,4,5]
l.reverse()
print(l)
#o/p:[5, 4, 3, 2, 1]





        


        

