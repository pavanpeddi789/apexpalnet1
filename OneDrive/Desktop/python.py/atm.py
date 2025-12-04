def check_balance(balance):
    if balance <1:
        return "insufficient amount\nyour balance is:",balance
    else:
        return"sufficent balance\nyour balance is:",balance
def deposite(amount):
    global balance
    if amount<=0:
        return "invalid deposit amount\nyour balance is:",balance  
    else:
        balance+=amount
        return "amount deposited successfully/nyour balance is : ",balance 
def withdraw(amount):
    global balance
    if amount<1:
        return " withdrawal unsucsessfull\nyour balance is",balance   
    elif amount>balance:
        return "insufficient balance\nyour balance is",balance
    else:
        balance-=amount
        return "withdrawn sucsessfull\nyour balance is:",balance
balance=30000
amount=int(input('enter a number:'))
print('welcome to the atm') 
print('choose your option')  
print('1 to check balance')  
print('2 to deposit to amount')  
print('3 to withdraw amoount')
print('4 to exit')
while True:
    n=int(input("choose your option"))
    if n==1:
        print(*check_balance(balance))
    elif n==2:
        print(*deposite(amount)) 
    elif n==3:
        print(*withdraw(amount)) 
    elif n==4:
        print('thank you for visiting')
    else:
        print('invalid option') 

'''check balance'''
#welcome to the atm
#choose your option
#1 to check balance
#2 to deposit to amount
#3 to withdraw amoount
#4 to exit
#choose your option1
#sufficent balance
#your balance is: 10000
'''deposit'''
#o/p: enter a number:2000
#welcome to the atm
#choose your option
#1 to check balance
#2 to deposit to amount
#3 to withdraw amoount
#4 to exit 
# choose your option2
#amount deposited successfully/nyour balance is :  12000
#choose your option 
'''withdrwan''' 
#enter a number:3000
#welcome to the atm
#choose your option
#1 to check balance
#2 to deposit to amount
#3 to withdraw amoount
#4 to exit
#choose your option3
#withdrawn sucsessfull
#your balance is: 7000
#choose your option 
'''exit'''
#welcome to the atm
#choose your option
#1 to check balance
#2 to deposit to amount
#3 to withdraw amoount
#4 to exit
#choose your option4
#thank you for visiting
'''invalid option'''
#choose your option5
#invalid option
   

