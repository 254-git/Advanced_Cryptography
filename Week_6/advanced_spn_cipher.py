# Larger S-Box
S_BOX = {
    'A':'Q','B':'W','C':'E','D':'R','E':'T','F':'Y','G':'U','H':'I',
    'I':'O','J':'P','K':'A','L':'S','M':'D','N':'F','O':'G','P':'H',
    'Q':'J','R':'K','S':'L','T':'Z','U':'X','V':'C','W':'V','X':'B',
    'Y':'N','Z':'M'
}


def substitute(text):
    result = ""

    for char in text.upper():
        if char.isalpha():
            result += S_BOX.get(char, char)
        else:
            result += char

    return result


def permute(text):
    chars = list(text)

    for i in range(0, len(chars) - 1, 2):
        chars[i], chars[i + 1] = chars[i + 1], chars[i]

    return "".join(chars)


def add_round_key(text, key):
    result = ""

    key = key.upper()

    for i, char in enumerate(text):

        if char.isalpha():

            p = ord(char) - ord('A')
            k = ord(key[i % len(key)]) - ord('A')

            result += chr(((p + k) % 26) + ord('A'))

        else:
            result += char

    return result


def spn_encrypt(plaintext, key, rounds):

    state = plaintext.upper()

    

    for r in range(rounds):

        print(f"\nRound {r+1}")

        state = add_round_key(state, key)
        print("After Key Addition :", state)

        state = substitute(state)
        print("After Substitution :", state)

        state = permute(state)
        print("After Permutation  :", state)

    return state


def avalanche_demo(text, key, rounds):

    print("\n========== AVALANCHE EFFECT ==========")

    modified = text[:-1] + ("A" if text[-1] != "A" else "B")

    cipher1 = spn_encrypt(text, key, rounds)
    cipher2 = spn_encrypt(modified, key, rounds)

    differences = sum(a != b for a, b in zip(cipher1, cipher2))

    print("\nOriginal Plaintext :", text.upper())
    print("Modified Plaintext :", modified.upper())

    print("\nCiphertext 1 :", cipher1)
    print("Ciphertext 2 :", cipher2)

    print(f"\nDifferent Characters: {differences}")


# Advanced spn cipher

plaintext = input("Enter plaintext : ")
key = input("Enter encryption key : ")
rounds = int(input("Enter number of rounds : "))

ciphertext = spn_encrypt(plaintext, key, rounds)


print("Final Ciphertext :", ciphertext)

avalanche_demo(plaintext, key, rounds)