# Logical operators combine multiple comparisons:
# and — both conditions must be True
# or — at least one condition must be True
# not — reverses the result (True → False)
# Basic logical examples
x = 8
print(x > 5 and x < 10) # True AND True -> True
print(x > 5 and x > 10) # True AND False -> False
print(x > 5 or x > 10) # True OR False -> True
print(not (x > 5)) # not True -> False


# Planning example: check if area meets two standards
area_ha = 15
population = 5000
has_green = area_ha > 10 and population < 8000
print(f"Meets both standards: {has_green}")

