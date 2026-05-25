import random
import string

while ch := input("Do you want to generate a random password? (y/n): ").lower():
    if ch == 'y':
        length = int(input("Enter the desired length of the password: "))
        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        print(f"Generated Password: {password}")
    elif ch == 'n':
        print("Exiting the password generator.")
        break
    else:
        print("Invalid input. Please enter 'y' or 'n'.")