def lfsr(seed, taps, length):
    register = seed.copy()
    sequence = []

    for _ in range(length):
        sequence.append(register[-1])

        feedback = 0
        for tap in taps:
            feedback ^= register[tap]

        register = [feedback] + register[:-1]

    return sequence


if __name__ == "__main__":
    # Initial seed
    seed = [1, 0, 1, 1]

    # Tap positions
    taps = [0, 2]

    # Number of bits
    length = 20

    sequence = lfsr(seed, taps, length)

    print("Seed:", seed)
    print("Tap Positions:", taps)
    print("Generated Sequence:")
    print("".join(map(str, sequence)))