def encrypt(text, shift):
    result = ""

    for ch in text.upper():
        if ch.isalpha():
            encrypted_char = chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            result += encrypted_char
        else:
            result += ch

    return result


def decrypt(text, shift):
    result = ""

    for ch in text.upper():
        if ch.isalpha():
            decrypted_char = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            result += decrypted_char
        else:
            result += ch

    return result

message = input("Enter your message: ")
shift = int(input("Enter the shift value: "))

print("\nChoose an option")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    encrypted = encrypt(message, shift)
    print("\nEncrypted Message:", encrypted)

elif choice == "2":
    decrypted = decrypt(message, shift)
    print("\nDecrypted Message:", decrypted)

else:
    print("\nInvalid choice!")