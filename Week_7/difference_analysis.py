plaintext1 = input("Enter the first plaintext: ").upper()
plaintext2 = input("Enter the second plaintext: ").upper()

print("\nComparison Results")
print("-" * 40)

max_length = max(len(plaintext1), len(plaintext2))

difference_count = 0

for i in range(max_length):
    char1 = plaintext1[i] if i < len(plaintext1) else "-"
    char2 = plaintext2[i] if i < len(plaintext2) else "-"

    if char1 == char2:
        status = "Same"
    else:
        status = "Different"
        difference_count += 1

    print(f"Position {i+1}: {char1} | {char2} --> {status}")

print("\nSummary")
print("-" * 40)
print(f"Total Differences: {difference_count}")

if difference_count == 0:
    print("Observation: The plaintexts are identical.")
elif difference_count <= 3:
    print("Observation: The plaintexts have only a few differences.")
else:
    print("Observation: The plaintexts differ significantly.")