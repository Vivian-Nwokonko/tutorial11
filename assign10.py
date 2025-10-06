#banking system app using python

#generate intro welcome to first bank
#sign up to create account or log in if you have one
#log in details, generate acc no
#after logging in, do you want to transfer, debit, check available bal
#print receipt of transaction done



import random
from time import sleep


def intro():
    print('\nWelcome to ZE bank...\n')
    sleep(1)
intro()
    
def enquiry():
    access = int(input('To create an account press 1: '))
    if access == 1:
                fname = input('enter your first name: ')
                sname = input('enter your second name: ') 
                fuName = fname + ' ' + sname
                accNum = random.randint(20000000, 90000000)
                sleep(1)
                print(f'\nWelcome {fuName}\nYour account number is: {accNum}')
    else:
            access = int(input('Invalid input, To create an account press 1: ')) 

    
    def transact():
       sleep(2)
       print('\nDo you want to perform a transaction....')
       balance = 4000000000
       sleep(2)
       amount = int(input('\nTo make a deposit press 1, to transfer press 2: '))
       if amount == 1:
              credit = int(input('enter a figure to deposit into your account: '))
              balance += credit
              sleep(1)
              print(f'\n{fuName},Your available balance is : {balance}')
       elif amount == 2:
              debit = int(input('\nEnter an amount you want to debit: '))
              if balance == 0:
                          sleep(1)
                          print('\ninsufficient fund, you cannot carry out the transaction')
              else:
                      balance -= debit
                      sleep(1)
                      print(f'\n{fuName},Transaction succesful....')
                      sleep(2)
                      print(f'Your account was debited with the sum of {debit}')
                      sleep(2)
                      print(f'\n{fuName},Your available balance is : {balance}')
                     
        
             
             
              


                
                    
                    
                    
                    
                    
       else:
             amount = int(input('To make a deposit press 1, to transfer press 2: '))
             
                          





    transact()





enquiry()   






