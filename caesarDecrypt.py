def caesar_decipher(text, key):
    decrypted = ""
    symbols = "!@#$&*"
    
    for char in text:
        if char in symbols:
            decrypted += " "
        elif char.isalpha():
            shift = key % 26
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base - shift) % 26 + base)
            decrypted += new_char
        else:
            decrypted += char  # Leave punctuation/numbers unchanged
    return decrypted

# Get input from user
while True:
    try:
        key = int(input("Enter the Caesar cipher key used to encrypt (1-25): "))
        if 1 <= key <= 25:
            break
        else:
            print("Key must be between 1 and 25.")
    except ValueError:
        print("Please enter a valid number.")

encrypted_text = input("Enter the encrypted text: ")

# Decrypt and print
decrypted_text = caesar_decipher(encrypted_text, key)
print("Decrypted text:", decrypted_text)
