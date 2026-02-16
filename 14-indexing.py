import time
import random
confirm = None
while not confirm == "Y" or "N" or "Q":
            credit_number = []
            credit_number.append(input("The 1st sequence of your credit card number: "))
            credit_number.append(input("The 2nd: "))
            credit_number.append(input("The 3rd: "))
            credit_number.append(input("The 4th: "))
            print("Please Confirm your credit card number:")
            print({credit_number[0]}, {credit_number[1]}, {credit_number[2]}, {credit_number[3]}, sep="-")
            confirm = input("Confirm? [Y or N] (Q to quit): ").upper()
            if confirm == "Q":
                  exit()
            if confirm == "Y":
                  time.sleep(2)
                  print("Processing...")
                  time.sleep(5)
                  break
generator0 = random.randint(0, 3)
generator1 = random.randint(0, 3)
generator2 = random.randint(0, 3)
generator3 = random.randint(0, 3)
print(f"Your credit card number has been confirmed.")
if generator0 == 0:
    generator0a = "1st"
elif generator0 == 1:
      generator0a = "2nd"
elif generator0 == 2:
      generator0a = "3rd"
elif generator0 == 3:
      generator0a = "4th"
if generator1 == 0:
    generator1a = "1st"
elif generator1 == 1:
      generator1a = "2nd"
elif generator1 == 2:
      generator1a = "3rd"
elif generator1 == 3:
      generator1a = "4th"
if generator2 == 0:
          generator2a = "1st"
elif generator2 == 1:
      generator2a = "2nd"
elif generator2 == 2:
      generator2a = "3rd"
elif generator2 == 3:
      generator2a = "4th"
if generator3 == 0:
    generator3a = "1st"
elif generator3 == 1:
      generator3a = "2nd"
elif generator3 == 2:
      generator3a = "3rd"
elif generator3 == 3:
      generator3a = "4th"
check0 = input(f"Enter the {generator0a} digit of your credit card number in the {credit_number[0]} sequence: ")
security0 = credit_number[0][generator0]
if bool(check0 in security0) == True:
      print(f"{check0} is {check0 in security0}")
else:
      exit(f"{check0} is False")
check1 = input(f"Enter the {generator1a} digit of your credit card number in the {credit_number[1]} sequence: ")
security1 = credit_number[1][generator1]
if bool(check1 in security1) == True:
      print(f"{check1} is {check1 in security1}")
else:
      exit(f"{check1} is False")
check2 = input(f"Enter the {generator2a} digit of your credit card number in the {credit_number[2]} sequence: ")
security2 = credit_number[2][generator2]
if bool(check2 in security2) == True:
      print(f"{check2} is {check2 in security2}")
else:
      exit(f"{check2} is False")
check3 = input(f"Enter the {generator3a} digit of your credit card number in the {credit_number[3]} sequence: ")
security3 = credit_number[3][generator3]
if bool(check3 in security3) == True:
      print(f"{check3} is {check3 in security3}")
else:
      exit(f"{check3} is False")
print("Your credit card number has been confirmed.")
print("Thank you for confirming your credit card number.")
exit()
