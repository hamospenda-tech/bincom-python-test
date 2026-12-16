a, b = 0, 1
total = 0
for _ in range(50):
    total += a
    a, b = b, a + b
print(total)