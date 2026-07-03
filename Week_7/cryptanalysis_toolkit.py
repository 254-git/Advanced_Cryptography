from collections import Counter


def calculate_differences(text1, text2):
    print("\n========== INPUT DIFFERENCE ANALYSIS ==========")

    max_length = max(len(text1), len(text2))
    differences = 0

    for i in range(max_length):
        char1 = text1[i] if i < len(text1) else "-"
        char2 = text2[i] if i < len(text2) else "-"

        if char1 != char2:
            differences += 1
            status = "Different"
        else:
            status = "Same"

        print(f"Position {i+1}: {char1} | {char2} --> {status}")

    print(f"\nTotal Differences: {differences}")

    return differences


def frequency_analysis(text):
    print("\n========== FREQUENCY ANALYSIS ==========")

    letters = [c for c in text.upper() if c.isalpha()]
    frequencies = Counter(letters)

    for letter in sorted(frequencies):
        print(f"{letter}: {frequencies[letter]}")

    return frequencies


def statistical_bias(text):
    print("\n========== STATISTICAL BIAS ==========")

    letters = [c for c in text.upper() if c.isalpha()]

    if len(letters) == 0:
        print("No alphabetic characters found.")
        return

    frequencies = Counter(letters)

    total = len(letters)

    highest = max(frequencies.values())
    lowest = min(frequencies.values())

    bias = (highest - lowest) / total

    print(f"Total Letters : {total}")
    print(f"Highest Frequency : {highest}")
    print(f"Lowest Frequency  : {lowest}")
    print(f"Bias Value : {bias:.2f}")

    if bias < 0.20:
        print("Observation: Low statistical bias.")
    elif bias < 0.50:
        print("Observation: Moderate statistical bias.")
    else:
        print("Observation: High statistical bias.")


def main():

    print("==============================================")
    print("      MINI CRYPTANALYSIS TOOLKIT")
    print("==============================================")

    plaintext1 = input("Enter first plaintext : ")
    plaintext2 = input("Enter second plaintext: ")

    calculate_differences(plaintext1, plaintext2)

    print("\nFrequency Analysis for First Plaintext")
    frequency_analysis(plaintext1)

    statistical_bias(plaintext1)

    print("\n========== ANALYSIS COMPLETE ==========")


if __name__ == "__main__":
    main()