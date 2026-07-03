from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate a 2048-bit RSA key pair
key = RSA.generate(2048)

private_key = key.export_key()
public_key = key.publickey().export_key()

# Save the private key
with open("rsa_private_key.pem", "wb") as file:
    file.write(private_key)

# Save the public key
with open("rsa_public_key.pem", "wb") as file:
    file.write(public_key)

print("RSA key pair generated successfully.")

# Load the public key
with open("rsa_public_key.pem", "rb") as file:
    public_key = RSA.import_key(file.read())

# Create an RSA encryption object
cipher_encrypt = PKCS1_OAEP.new(public_key)

# Get a message from the user
message = input("Enter a message to encrypt: ")

# Encrypt the message
ciphertext = cipher_encrypt.encrypt(message.encode())

print("\nEncrypted Message:")
print(ciphertext)

# Load the private key
with open("rsa_private_key.pem", "rb") as file:
    private_key = RSA.import_key(file.read())

# Create an RSA decryption object
cipher_decrypt = PKCS1_OAEP.new(private_key)

# Decrypt the message
plaintext = cipher_decrypt.decrypt(ciphertext)

print("\nDecrypted Message:")
print(plaintext.decode())