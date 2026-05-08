import sys
from Crypto.Cipher import AES
import itertools
import string


if len(sys.argv) > 1:
    target_starts = sys.argv[1]
else:
    target_starts = string.ascii_uppercase


key_strings = (
    first + ''.join(rest) 
    for first in target_starts
    for rest in itertools.product(string.ascii_uppercase, repeat=5)
    )

with open("assignment-ciphertext", "rb") as f:
    ciphertext = f.read()
with open("assignment-nonce", "rb") as f:
    nonce = f.read()

def is_valid_english(data):
    if not data:
        return False
    # Count printable characters (space through ~)
    printable_count = sum(1 for b in data if 32 <= b <= 126)
    ratio = printable_count / len(data)
    return ratio > 0.95  # Adjust threshold

for key_string in key_strings:
    string_key = key_string + key_string + key_string + key_string
    # string_key = string_key + string_key + string_key + string_key
    # Convert the key string to bytes
    key_bytes = bytes(string_key, 'utf-8')
    key = key_bytes

    # Decrypt with AES in EAX mode
    cipher_dec = AES.new(key, AES.MODE_EAX, nonce=nonce)
    plaintext = cipher_dec.decrypt(ciphertext)

    try:
        if is_valid_english(plaintext):
            actual_text = plaintext.decode('utf-8')
            print("Decrypted plaintext:", actual_text)
            print("Key used for decryption:", key_string)
            break
    except UnicodeDecodeError:
        continue #wrong key, try the next one
