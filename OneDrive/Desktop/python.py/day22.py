#counting vowels and digits and consonants
'''def vowel_digit_cons(s):
    v=0
    d=0
    c=0
    for i in s:
        if i in "aeiou":
            v+=1
        elif 48<=ord(i)<=57:
            d+=1
        else:
            c+=1
    return f" vowel count:{v}\nconsnants count:{c}\ndigits count:{d}"
s=input("enter a string:").lower()  
print(vowel_digit_cons(s))  '''
#enter a string:pavanreddy123
#vowel count:3
#consnants count:7
#digits count:3  
'''password checking'''
'''def password_check(p):
    if len(p)<8:
        return "not a strong password"
    cap=False
    small=False
    digit=False
    special=False
    for i in p:
        if 65<=ord(i) <=90:
            cap=True
        elif 97<=ord(i) <=122:
            small=True
        elif 48<=ord(i)<=57:
            digit=True
        else:
            special=True
    if cap and small and digit and special:
        return "strong password" 
    else:
        return "not a strong password"
p=input('enter a password:') 
print(password_check(p))'''
#enter a password:Pavan@123
#strong password
#enter a password:PAVAN@123
#''not a strong password

