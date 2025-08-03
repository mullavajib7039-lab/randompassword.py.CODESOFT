import random
import string

Length=int(input("Enter the password length: "))
string.ascii_uppercase="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
string.ascii_lowercase="abcdefghijklmnopqrstuvwxyz"
string.digits="1234567890"
string.punctuation="!@}~#$%^&*()_+-*{[]|/><.,:;"
passwords=(string.ascii_uppercase+string.ascii_lowercase+string.digits+string.punctuation)
password="".join(random.choice(passwords) for _ in range(Length))
print("Generated password: "+password)
