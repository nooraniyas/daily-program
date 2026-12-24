s = {10, 50, 20, 80, 30}

largest = None

for i in s:
    if largest is None or i > largest:
        largest = i

print("Largest =", largest)