# Python follows standard mathematical order: Parentheses, Exponents,
# Multiplication/Division, Addition/Subtraction
# Without parentheses: multiplication happens before addition
result1 = 500 + 250 * 0.45
print(f"500 + 250 * 0.45 = {result1}") # 250*0.45 = 112.5, then + 500
# With parentheses: controls the order
result2 = (500 + 250) * 0.45
print(f"(500 + 250) * 0.45 = {result2}")