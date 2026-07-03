from lfsr import lfsr


def randomness_test(sequence):
    zeros = sequence.count(0)
    ones = sequence.count(1)


    print("Binary Sequence:")
    print("".join(map(str, sequence)))

    print("\nStatistics")
    print("----------------------------")
    print(f"Number of 0s : {zeros}")
    print(f"Number of 1s : {ones}")

    if abs(zeros - ones) <= 2:
        print("\nResult: The sequence appears reasonably balanced.")
    else:
        print("\nResult: The sequence does not appear balanced.")


# Generate a sequence using the LFSR
seed = [1, 0, 1, 1]
taps = [0, 2]
length = 20

sequence = lfsr(seed, taps, length)

# Test the generated sequence
randomness_test(sequence)