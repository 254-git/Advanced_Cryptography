print("     DIFFIE-HELLMAN KEY EXCHANGE")

# Public values
p = int(input("Enter Public Prime (p): "))
g = int(input("Enter Generator (g): "))

# Private keys
alice_private = int(input("Enter Alice's Secret Key: "))
bob_private = int(input("Enter Bob's Secret Key: "))

# Generate public keys
alice_public = pow(g, alice_private, p)
bob_public = pow(g, bob_private, p)

# Compute shared secrets
alice_shared = pow(bob_public, alice_private, p)
bob_shared = pow(alice_public, bob_private, p)

print("\n========== RESULTS ==========")

print(f"Public Prime (p): {p}")
print(f"Generator (g): {g}")

print(f"\nAlice's Public Key: {alice_public}")
print(f"Bob's Public Key: {bob_public}")

print(f"\nAlice's Shared Secret: {alice_shared}")
print(f"Bob's Shared Secret: {bob_shared}")

if alice_shared == bob_shared:
    print("\nKey Exchange Successful!")
    print(f"Shared Secret: {alice_shared}")
else:
    print("\nKey Exchange Failed!")