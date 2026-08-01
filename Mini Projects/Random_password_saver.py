import random
import string

site = input("Enter the site name: ")

password = ''.join(
    random.choice(
        string.ascii_letters +
        string.digits  
    ) for i in range(12)
)

with open("passwords.txt", "a") as file:
    file.write(f"{site}: {password}\n")

print(f"Password for {site} saved successfully.")