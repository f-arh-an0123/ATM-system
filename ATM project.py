name=str(input("Enter you name:"))
t_balance=float(input("Enter your account balace:"))
print("Please select one option:")
while True:
    print("Menu:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice=int(input("Please enter your choice:"))
    if choice ==1:
        print("Your total balance is",t_balance)
    elif choice ==2:
        d_amount=float(input("Please enter deposit amount:"))
        print("Congratulations! transaction succeed.")
        t_balance+=d_amount
        print("Your total balance is:",t_balance)
    elif choice ==3:
        w_amount=float(input("Please enter withdraw amount:"))
        if w_amount>t_balance:
            print("Insufficient Balance!")
        else:
            print("Congratulations! transaction succeed.")
            t_balance-=w_amount
            print("Your remaininig balance is:",t_balance)
    elif choice ==4:
        print("Thanks You!",name)    
    else:
        print("Invalid choice please try again!")  
        
    

 
    
    
    
    
