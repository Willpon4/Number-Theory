"""
    Author: William Ponczak
    Date: 09/13/2025
    Class: CS327

    This is a Utility File for encrypting, decrypting and deciphering ASCII
    text documents using an affine cipher.

"""

def decryption():
    #Decryption methd
    return

def encryption(a: int, b: int, m: int):
    # Encryption method

    result = (a * m + b) % 128


    return

def decipher():
    # Decipher method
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
    