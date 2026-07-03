from collections import Counter

# Simple Encryption (SPN-inspired)

S_BOX = {
    'A':'Q','B':'W','C':'E','D':'R','E':'T','F':'Y',
    'G':'U','H':'I','I':'O','J':'P','K':'A','L':'S',
    'M':'D','N':'F','O':'G','P':'H','Q':'J','R':'K',
    'S':'L','T':'Z','U':'X','V':'C','W':'V','X':'B',
    'Y':'N','Z':'M'
}


def encrypt(text):

    substituted = ""

    for ch in text.upper():
        if ch.isalpha():
            substituted += S_BOX.get(ch, ch)
        else:
            substituted += ch

    chars = list(substituted)

    for i in range(0, len(chars)-1, 2):
        chars[i], chars[i+1] = chars[i+1], chars[i]

    return "".join(chars)

# Avalanche Effect

def avalanche_effect(cipher1, cipher2):

    print("\n========== AVALANCHE EFFECT ==========")

    length = max(len(cipher1), len(cipher2))

    differences = 0

    for i in range(length):

        c1 = cipher1[i] if i < len(cipher1) else "-"
        c2 = cipher2[i] if i < len(cipher2) else "-"

        if c1 != c2:
            differences += 1

    percentage = (differences / length) * 100

    print(f"Different Characters : {differences}")
    print(f"Avalanche Percentage : {percentage:.2f}%")

    return differences

# Difference Analysis

def difference_analysis(text1, text2):

    print("\n========== DIFFERENCE ANALYSIS ==========")

    differences = 0

    for i in range(max(len(text1), len(text2))):

        a = text1[i] if i < len(text1) else "-"
        b = text2[i] if i < len(text2) else "-"

        if a != b:
            differences += 1

    print(f"Total Differences : {differences}")

    return differences

# Frequency Distribution

def frequency_distribution(text):

    print("\n========== FREQUENCY DISTRIBUTION ==========")

    letters = [c for c in text if c.isalpha()]
    counts = Counter(letters)

    total = len(letters)

    for letter in sorted(counts):

        percent = (counts[letter] / total) * 100

        print(f"{letter} : {counts[letter]} ({percent:.2f}%)")

    return counts

# Statistical Report

def statistical_report(frequencies):

    print("\n========== STATISTICAL REPORT ==========")

    values = list(frequencies.values())

    highest = max(values)
    lowest = min(values)
    average = sum(values) / len(values)

    print(f"Highest Frequency : {highest}")
    print(f"Lowest Frequency  : {lowest}")
    print(f"Average Frequency : {average:.2f}")

    if highest - lowest <= 1:
        print("Observation : Very balanced distribution.")
    elif highest - lowest <= 3:
        print("Observation : Moderate variation.")
    else:
        print("Observation : High variation.")

# Main Program

print("="*60)
print("        BLOCK CIPHER SECURITY ANALYZER")
print("="*60)

plaintext1 = input("Enter first plaintext : ").upper()
plaintext2 = input("Enter second plaintext: ").upper()

cipher1 = encrypt(plaintext1)
cipher2 = encrypt(plaintext2)

print("\nCiphertext 1 :", cipher1)
print("Ciphertext 2 :", cipher2)

avalanche_effect(cipher1, cipher2)

difference_analysis(plaintext1, plaintext2)

frequencies = frequency_distribution(cipher1)

statistical_report(frequencies)

print("\nAnalysis Complete.")