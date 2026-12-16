data = "0101101011101011011101101000111"
run = 0
output = ""
for bit in data:
   if bit == "1":
        run += 1
   else:
        run = 0
   if run == 3:
        output += "1"
        run = 0
   else:
        output += "0"
print(output)