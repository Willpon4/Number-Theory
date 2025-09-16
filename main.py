"""
    Author: William Ponczak
    Date: 09/13/2025
    Class: CS327

    This is a Utility File for encrypting, decrypting and deciphering ASCII
    text documents using an affine cipher.

"""

import sys
import re


def egcd(a: int, b: int):
   
    x0, x1 = 1, 0
    y0, y1 = 0, 1
    while b != 0:
        quotient = a // b

        a, b = b, a % b

        x0, x1 = x1, x0 - quotient * x1
        y0, y1 = y1, y0 - quotient * y1

    gcd = a
    x = x0
    y = y0

    return gcd, x, y

def is_key_valid(a: int, b: int):
    gcd, _, _, = egcd(a, 128)
    return gcd == 1

def decryption(text: str, a: int, b: int):
    #Decryption methd

    gcd, a1, _, = egcd(a, 128)
    a1 = a1 % 128
    
    result = ""
    for char in text:
        c = ord(char)
        decrypted = (a1 * (c - b)) % 128
        result += chr(decrypted)

        return result

def encryption(a: int, b: int, text: int):
    # Encryption method

    result = ""

    for char in text:
        m = ord(char)
        encrypted = (a * m + b) % 128
        result += chr(encrypted)

    return result

def decipher(text: str, dictionary_file):
    # Decipher method

    with open(dictionary_file, 'r') as f:
        dictionary = set(word.strip().lower() for word in f)
    
    best_score = 0
    best_key = None
    best_text = ""

    #tryign all keys
    for a in range(1, 128):
        if not is_key_valid(a, 0):
            continue
        for b in range(128):
            try:
                decrypted = decryption(text, a, b)

                #count word
                words = re.findall(r'[a-zA-Z]{3,}', decrypted.lower())
                valid_words = sum(1 for word in words if word in dictionary)

                if valid_words > best_score:
                    best_score = valid_words
                    best_key = (a, b)
                    best_text = decrypted
            except:
                continue
    return best_key, best_text
    


    return

def affine_cipher(a: int, b: int, m: int):
    """affine cipher

    Args:
        a (int): ASCII character 
        b (int): ASCII character
        m (int): character in plaintext message

    Returns:
        _type_: _description_
    """


    if (a > 127 or a < 0) or (b > 127 or b < 0):
        return -1
    

# command line part
if len(sys.argv) < 2:
    print("Usage: python affine.py [encrypt|decrypt|decipher] [arguments...]")
    sys.exit(1)

command = sys.argv[1]

if command == "encrypt":
    plaintext_file, output_file, a, b = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    
    if not is_key_valid(a, b):
        print(f"The key pair ({a}, {b}) is invalid, please select another key.")
        sys.exit(1)
    
    with open(plaintext_file, 'r') as f:
        plaintext = f.read()
    
    ciphertext = encryption(plaintext, a, b)
    
    with open(output_file, 'w') as f:
        f.write(ciphertext)

elif command == "decrypt":
    ciphertext_file, output_file, a, b = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    
    if not is_key_valid(a, b):
        print(f"The key pair ({a}, {b}) is invalid, please select another key.")
        sys.exit(1)
    
    with open(ciphertext_file, 'r') as f:
        ciphertext = f.read()
    
    plaintext = decryption(ciphertext, a, b)
    
    with open(output_file, 'w') as f:
        f.write(plaintext)

elif command == "decipher":
    ciphertext_file, output_file, dictionary_file = sys.argv[2], sys.argv[3], sys.argv[4]
    
    with open(ciphertext_file, 'r') as f:
        ciphertext = f.read()
    
    best_key, best_text = decipher(ciphertext, dictionary_file)
    
    if best_key:
        with open(output_file, 'w') as f:
            f.write(f"{best_key[0]} {best_key[1]}\n")
            f.write("DECIPHERED MESSAGE:\n")
            f.write(best_text)
    else:
        print("Could not decipher the text.")
    