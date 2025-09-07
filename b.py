import random
a = "7777"
b = "7"
credit_number = [(b)]
generator = random.randint(0, 3)
print(generator)
print(credit_number[0][generator] in a)