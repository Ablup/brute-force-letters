from Crypto.Cipher import AES

try:
    with open("ciphertext", "rb") as f:
        ciphertext = f.read()
    with open("nonce", "rb") as f:
        nonce = f.read()
    with open("key", "rb") as f:
        key = f.read()

    # Decrypt with AES in EAX mode
    cipher_dec = AES.new(key, AES.MODE_EAX, nonce=nonce)
    plaintext = cipher_dec.decrypt(ciphertext)

    print("Decrypted plaintext:", plaintext.decode('utf-8'))
except Exception as e:
    print("Error occurred:", e)