from cryptography.fernet import Fernet

# Generate a secret key
key = Fernet.generate_key()

# Create a Fernet object
f = Fernet(key)

# Message to encrypt
message = b"Encryption successful"

# Encrypt the message
token = f.encrypt(message)

print("Encrypted Message:")
print(token)

# Decrypt the message
print("\nDecrypted Message:")
print(f.decrypt(token).decode())