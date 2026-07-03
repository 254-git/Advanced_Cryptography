from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

# Generate a random 16-byte AES key
key = get_random_bytes(16)

# Create an AES cipher in CBC mode
cipher = AES.new(key, AES.MODE_CBC)

# Read the contents of secret.txt
with open("secret.txt", "rb") as file:
    plaintext = file.read()

# Encrypt the file
ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))

# Save the encrypted data
with open("encrypted.bin", "wb") as file:
    file.write(cipher.iv)
    file.write(ciphertext)

print("File encrypted successfully.")

# Read the encrypted file
with open("encrypted.bin", "rb") as file:
    iv = file.read(16)
    ciphertext = file.read()

# Create a cipher for decryption
cipher = AES.new(key, AES.MODE_CBC, iv)

# Decrypt the data
decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)

# Save the decrypted text
with open("decrypted.txt", "wb") as file:
    file.write(decrypted)

# Save another copy as recovered.txt
with open("recovered.txt", "wb") as file:
    file.write(decrypted)

print("File decrypted successfully.")