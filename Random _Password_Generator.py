# Random Password Generator

# Import random module
import random
# Import string module
import string

print("Welcome to our Random password Generater: ")

def main():

     # Take password length from user
    length = int(input("Enter the length of password you want: "))

    # Lowercase letters
    lowerD = string.ascii_lowercase

    # Uppercase letters
    upperD = string.ascii_uppercase

    # Numbers
    digitD = string.digits 

    # Special symbols
    symbolD = string.punctuation

    # Combine all characters
    combine = lowerD + upperD + digitD + symbolD

    # Randomly select characters
    x = random.sample(combine, length) #randomly characters select karta hai.

    password = "".join(x)  # List ke characters ko jod kar string banata hai.

    # Display the generated password
    print("The random password is : ",password)

    # Call the function
    main()

# Start the program
main()