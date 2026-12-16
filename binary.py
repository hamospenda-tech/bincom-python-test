import random

text = "".join(random.choice("01") for _ in range(4))
number = int(text, 2)
print("Number:", number, "Binary:", text)