def generate_keystream(key, length):
    keystream = []

    for i in range(length):
        keystream.append(key[i % len(key)])

    return keystream


def rc4_encrypt(message, key):
    keystream = generate_keystream(key, len(message))
    encrypted = []

    for i in range(len(message)):
        encrypted.append(ord(message[i]) ^ keystream[i])

    return encrypted


def rc4_decrypt(ciphertext, key):
    keystream = generate_keystream(key, len(ciphertext))
    decrypted = ""

    for i in range(len(ciphertext)):
        decrypted += chr(ciphertext[i] ^ keystream[i])

    return decrypted


message = input("Enter a message: ")

# Simple numeric key
key = [5, 12, 23, 9]

ciphertext = rc4_encrypt(message, key)

print("\nCiphertext:")
print(ciphertext)

plaintext = rc4_decrypt(ciphertext, key)

print("\nDecrypted Message:")
print(plaintext)