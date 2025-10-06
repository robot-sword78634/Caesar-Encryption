import random
import string

def caesar_cipher(text, key):
    encrypted = ""
    symbols = "!@#$&*"
    
    for char in text:
        if char == " ":
            encrypted += random.choice(symbols)
        elif char.isalpha():
            shift = key % 26
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            encrypted += new_char
        else:
            encrypted += char  # Leave non-alphabetic, non-space characters unchanged
    return encrypted

# Get input from user
text = input("Enter the text to encrypt: ")
while True:
    try:
        key = int(input("Enter a Caesar cipher key (1-25): "))
        if 1 <= key <= 25:
            break
        else:
            print("Key must be between 1 and 25.")
    except ValueError:
        print("Please enter a valid number.")

# Encrypt and print
encrypted_text = caesar_cipher(text, key)
print("Encrypted text:", encrypted_text)
