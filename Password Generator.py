import random
chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789{}[]*-+-!@#$%^&*()<>?|()"
length=int(input("Enter the length"))
password = ""

for a in range(length):
    password += random.choice(chars)
print(password)