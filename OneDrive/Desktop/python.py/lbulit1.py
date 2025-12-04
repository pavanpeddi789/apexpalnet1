'''def add_element(list,element):
    list.append(element)
    return list
list=list(map(int,input('enter a numbers:').split()))   
element=int(input('enter a number:')) 
print(add_element(list,element))  
#o/p:enter a numbers:22 33 44
#enter a number:55
#[22, 33, 44, 55]'''
'''removing elemt in list'''  
'''def remove_element(list,element):
    list.remove(element)
    return list
list=list(map(int,input('enter a list:').split()))
element=int(input('enter a elemnt:'))
print(remove_element(list,element))
#o/p:enter a list:3 4 5 6
#enter a elemnt:4
#[3, 5, 6]'''
'''minimummum elemnt in a list'''
'''def min_element(list):
    m=list[0]
    for i in range(len(list)):
        if list[i]<m:
            m=list[i]
    return m
list= list=list(map(int,input('enter a list:').split()))   
print(min_element(list))  
#enter a list:23 45 67 78 89
#23 
max elemt
def max_elemnt(l):
    m=l[0]
    for i in range(len(l)):
        if l[i]>m:
            m=l[i]
    return m
list= list=list(map(int,input('enter a list:').split()))  
print(max_elemnt(list))  
#o/p:enter a list:23 34 56 67
#67  '''  
'''sum of lelemnts'''
def sum_elemnts(l):
    s=sum(l)
    return s
l=list(map(int,input('enter a list:').split())) 
print(sum(l))
#o/p:enter a list:11 22 12
45



