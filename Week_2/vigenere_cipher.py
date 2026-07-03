def encrypt(message, keyword):
    result = ""
    keyword = keyword.upper()
    key_index = 0

    for ch in message.upper():
        if ch.isalpha():
            shift = ord(keyword[key_index % len(keyword)]) - ord('A')
            encrypted_char = chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
            result += encrypted_char
            key_index += 1
        else:
            result += ch

    return result


def decrypt(message, keyword):
    result = ""
    keyword = keyword.upper()
    key_index = 0

    for ch in message.upper():
        if ch.isalpha():
            shift = ord(keyword[key_index % len(keyword)]) - ord('A')
            decrypted_char = chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
            result += decrypted_char
            key_index += 1
        else:
            result += ch

    return result

message = input("Enter your message: ")
keyword = input("Enter the keyword: ")

print("\nChoose an option")
print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":
    encrypted = encrypt(message, keyword)
    print("\nEncrypted Message:", encrypted)

elif choice == "2":
    decrypted = decrypt(message, keyword)
    print("\nDecrypted Message:", decrypted)

else:
    print("\nInvalid choice!")


