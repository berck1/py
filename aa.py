import time
confirm = None
while not confirm == "Y" or "N" or "Q":
      credit_number = ["a", "b", "c", "d"]
      while not len(credit_number[0]) == 4 and len(credit_number[1]) == 4 and len(credit_number[2]) == 4 and len(credit_number[3]) == 4:
            credit_number.remove("a")
            credit_number.remove("b")
            credit_number.remove("c")
            credit_number.remove("d")
            print(credit_number)
            credit_number.append(input("The 1st sequence of your credit card number: "))
            print(credit_number)
            print(len(credit_number[0]))
            credit_number.append(input("The 2nd: "))
            print(credit_number)
            print(len(credit_number[1]))
            credit_number.append(input("The 3rd: "))
            print(credit_number)
            print(len(credit_number[2]))
            credit_number.append(input("The 4th: "))
            print(credit_number)
            print(len(credit_number[3]))
            print("Please Confirm your credit card number:")
            print(f"{credit_number[0]}-{credit_number[1]}-{credit_number[2]}-{credit_number[3]}")
            print(credit_number)
            confirm = input("Confirm? [Y or N] (Q to quit): ").upper()
            if confirm == "Q":
                  exit()
            if confirm == "Y":
                time.sleep(2)
                print("Processing...")
                time.sleep(5)
                break
print("out")