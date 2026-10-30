size = 5

for i in range(size,0,-1):
    spaces = size - i - 1
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)