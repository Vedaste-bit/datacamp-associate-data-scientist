# x += 5 # same as: x = x + 5
# x -= 3 # same as: x = x - 3
# x *= 2 # same as: x = x * 2
# x /= 4 # same as: x = x / 4
# Basic examples
count = 0
count += 1 # add 1
print(count)
count += 1
print(count)
count += 10
print(count)
# Planning example: accumulate total area
total = 0
total += 120 # zone A
total += 85 # zone B
total += 200 # zone C
print(f"Total area: {total} ha")