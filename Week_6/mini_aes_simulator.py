# AES-inspired S-Box
S_BOX = {
    'A':'Q','B':'W','C':'E','D':'R','E':'T','F':'Y',
    'G':'U','H':'I','I':'O','J':'P','K':'A','L':'S',
    'M':'D','N':'F','O':'G','P':'H','Q':'J','R':'K',
    'S':'L','T':'Z','U':'X','V':'C','W':'V','X':'B',
    'Y':'N','Z':'M'
}


def key_mixing(text, key):
    result = ""
    key = key.upper()

    for i, char in enumerate(text.upper()):

        if char.isalpha():

            p = ord(char) - ord('A')
            k = ord(key[i % len(key)]) - ord('A')

            result += chr(((p + k) % 26) + ord('A'))

        else:
            result += char

    return result


def substitution(text):

    result = ""

    for char in text:
        if char.isalpha():
            result += S_BOX.get(char, char)
        else:
            result += char

    return result


def permutation(text):

    chars = list(text)

    for i in range(0, len(chars)-1, 2):
        chars[i], chars[i+1] = chars[i+1], chars[i]

    return "".join(chars)


def encrypt(plaintext, key, rounds):

    state = plaintext.upper()

    print("\n========== AES ENCRYPTION ==========")

    for round_number in range(1, rounds + 1):

        print(f"\nRound {round_number}")

        state = key_mixing(state, key)
        print("After Key Mixing :", state)

        state = substitution(state)
        print("After Substitution :", state)

        state = permutation(state)
        print("After Permutation :", state)

    return state


# MAIN PROGRAM 


print(" Mini AES-Inspired Encryption Simulator")


plaintext = input("Enter plaintext: ")
key = input("Enter encryption key: ")
rounds = int(input("Enter number of rounds: "))

ciphertext = encrypt(plaintext, key, rounds)


print("Final Ciphertext:", ciphertext)
