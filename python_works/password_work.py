"""passcode = (input("Enter the password: "))
password= "secret123"
if passcode == password:
    print("Access Granted")
else:
    print("Access Denied")
"""
# Python3 code to validate a password

# A utility function to check
# whether a password is valid or not
"""def isValid(password):

    # for checking if password length
    # is between 8 and 15
    if (len(password) < 8 or len(password) > 15):
        return False

    # to check space
    if (" " in password):
        return False

    if (True):
        count = 0

        # check digits from 0 to 9
        arr = ['0', '1', '2', '3', 
        '4', '5', '6', '7', '8', '9']

        for i in password:
            if i in arr:
                count = 1
                break

        if count == 0:
            return False

    # for special characters
    if True:
        count = 0

        arr = ['@', '#','!','~','$','%','^',
                '&','*','(',',','-','+','/',
                ':','.',',','<','>','?','|']

        for i in password:
            if i in arr:
                count = 1
                break
        if count == 0:
            return False

    if True:
        count = 0

        # checking capital letters
        for i in range(65, 91):

            if chr(i) in password:
                count = 1

        if (count == 0):
            return False

    if (True):
        count = 0

        # checking small letters
        for i in range(97, 123):

            if chr(i) in password:
                count = 1

        if (count == 0):
            return False

    # if all conditions fails
    return True

# Driver code
password1 = "GeeksForGeeks"

if (isValid([i for i in password1])):
    print("Valid Password")
else:
    print("Invalid Password!!!")

password2 = "Geek$ForGeeks7"
if (isValid([i for i in password2])):
    print("Valid Password")
else:
    print("Invalid Password!!!")

# This code is contributed by mohit kumar 29"""

import getpass

def validate_password(password):
    has_digit = False
    has_uppercase = False
    has_lowercase = False
    has_special_char = False

    # Check for length
    if len(password) < 8:
        print("Error: Password must be at least 8 characters long.")
        return False

    # Check for character types using a for loop
    for char in password:
        if char.isdigit():
            has_digit = True
        elif char.isupper():
            has_uppercase = True
        elif char.islower():
            has_lowercase = True
        elif not char.isalnum(): # Checks for non-alphanumeric characters (symbols)
            has_special_char = True

    # Check if all criteria are met
    if not has_digit:
        print("Error: Password must contain at least one digit.")
        return False
    if not has_uppercase:
        print("Error: Password must contain at least one uppercase letter.")
        return False
    if not has_lowercase:
        print("Error: Password must contain at least one lowercase letter.")
        return False
    if not has_special_char:
        print("Error: Password must contain at least one special character.")
        return False

    return True

# Main loop to get and validate password
while True:
    user_password = getpass.getpass("Enter your password: ")
    if validate_password(user_password):
        print("Password accepted!")
        break
    else:
        print("Please try again.")