# Simple substitution table (S-Box)
sbox = {
    'A': 'Q', 'B': 'W', 'C': 'E', 'D': 'R',
    'E': 'T', 'F': 'Y', 'G': 'U', 'H': 'I',
    'I': 'O', 'J': 'P', 'K': 'A', 'L': 'S',
    'M': 'D', 'N': 'F', 'O': 'G', 'P': 'H',
    'Q': 'J', 'R': 'K', 'S': 'L', 'T': 'Z',
    'U': 'X', 'V': 'C', 'W': 'V', 'X': 'B',
    'Y': 'N', 'Z': 'M'
}


def substitute(text):
    result = ""

    for char in text.upper():
        if char.isalpha():
            result += sbox[char]
        else:
            result += char

    return result


def permute(text):
    characters = list(text)

    for i in range(0, len(characters) - 1, 2):
        characters[i], characters[i + 1] = characters[i + 1], characters[i]

    return "".join(characters)

plaintext = input("Enter plaintext: ")

substituted = substitute(plaintext)
ciphertext = permute(substituted)

print("\nPlaintext      :", plaintext.upper())
print("After S-Box    :", substituted)
print("Ciphertext     :", ciphertext)