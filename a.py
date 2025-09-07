import random
credit_number0 = input("The 1st sequence of your credit card number: ")
generator0 = random.randint(0, 3)
security0 = credit_number0[generator0]
generator0 = generator0 + 1
credit_number0 = int(credit_number0)
if generator0 == 1:
    generator0a = "1st"
elif generator0 == 2:
    generator0a = "2nd"
elif generator0 == 3:
    generator0a = "3rd"
elif generator0 == 4:
    generator0a = "4th"
check0 = int(input(f"Enter the {generator0a} digit of your credit card number in the {credit_number0} sequence: "))
if credit_number0[generator0] in check0 == True:
    print({credit_number0[str(generator0)]} in {check0})
else:
    exit("")
check0 = int(check0)
if check0 == security0:
                print("Your credit card number has been confirmed.")
                print("Thank you for confirming your credit card number.")
                exit()
else:
                print("Credit Card Number Denied! Exiting...")
                exit()