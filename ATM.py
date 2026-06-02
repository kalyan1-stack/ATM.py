password=int(input("Plz enter password:"))
balence=1000
while True:
    print("\n   ATM MENU   ")
    print("1. Check Balence")
    print("2. With Draw    ")
    print("3. Deposite     ")
    print("4. change password")
    print("5. Exit         ")
    
    choice=int(input("Enter your option in the above list:"))
    
    if choice==1:
        print(f"{balence} balence")
        
    elif choice==2:    
        amount=int(input("Enter with draw amount:"))
        if amount <= balence:
             balence-=amount
             print(f"{amount} is with draw")
             print(f"{balence} is remaining")
        else:
            print("insufficiant money")    
            
    elif choice==3:        
        amount=int(input("Enter deposite amount:"))
        balence+=amount
        print(f"{amount} is deposited")
        print(f"{balence} is remaining")
        
    elif choice==4:    
       old_pass=int(input("Enter old password:"))
       if old_pass==password:
            new_pass=int(input("Create new password:"))
            password=new_pass
            print("password changed successfully")
            print(f"{password} is the new password")
       else:
            print("Enter correct password")
            
    elif choice==5:
        print("Thanks for using this ATM")
        break
        
    else:
        print("invalid option")    
        print("Plz Use options with in the ATM MENU")
                 
