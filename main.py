import random
import string

lower = string.ascii_lowercase
upper = string.ascii_uppercase
num = string.digits
symbols = string.punctuation

characters = lower + upper + num + symbols

while True:
    try:
        length = int(input("Enter the length of password(1-10):"))
        
        if length < 1:
            print("Password length must be at least 1.")
            continue

        if length > 10:
            print("Password length is too long.")
            continue

        break

    except ValueError:
        print ("Please entera a number.")


temp = random.sample(characters,length)
password = "".join(temp)

print("Generated password:", password)