#ATM Application
Balance = 100000
while True:
    card = input("Insert the card: ").strip()
    
    if card == "d":
        print("Welcome Pooja")
        password = int(input("Enter the password: "))
        if password == 3456:
            option = int(input("Choose the option\n1. Balance Enquiry\n2. Withdraw\n"))
            if option == 1:
                print("Your balance is:", Balance)
            elif option == 2:
                amount = int(input("Enter the amount: "))
                if amount <= Balance:
                    Balance -= amount
                    print("Your remaining account balance:", Balance)
                else:
                    print("Insufficient balance")
            else:
                print("Enter the correct option")
        else:
            print("Invalid Password")

    elif card == "e":
        print("Welcome Ragini")
        password = int(input("Enter the password: "))
        if password == 5678:
            option = int(input("Choose the option\n1. Balance Enquiry\n2. Withdraw\n"))
            if option == 1:
                print("Your balance is:", Balance)
            elif option == 2:
                amount = int(input("Enter the amount: "))
                if amount <= Balance:
                    Balance -= amount
                    print("Your remaining account balance:", Balance)
                else:
                    print("Insufficient balance")
            else:
                print("Enter the correct option")
        else:
            print("Invalid Password")

    elif card == "c":
        print("Welcome Nikitha")
        password = int(input("Enter the password: "))
        if password == 1234:
            option = int(input("Choose the option\n1. Balance Enquiry\n2. Withdraw\n"))
            if option == 1:
                print("Your balance is:", Balance)
            elif option == 2:
                amount = int(input("Enter the amount: "))
                if amount <= Balance:
                    Balance -= amount
                    print("Your remaining account balance:", Balance)
                else:
                    print("Insufficient balance")
            else:
                print("Enter the correct option")
        else:
            print("Invalid Password")
    
    else:
        print("Invalid card")

