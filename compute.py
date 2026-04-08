import hashlib

# SHA-256 hash of 'hello world'
text = 'hello world'
sha256_hash = hashlib.sha256(text.encode()).hexdigest()
print(f"SHA-256 of '{text}': {sha256_hash}")

# First 20 Fibonacci numbers
fibs = [0, 1]
for _ in range(18):
    fibs.append(fibs[-1] + fibs[-2])

print(f"\nFirst 20 Fibonacci numbers:")
print(fibs)
