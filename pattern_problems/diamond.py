size = 5

# Upper triangle
for i in range(size):
    spaces = size - i - 1
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)

# Lower triangle
for i in range(size - 2, -1, -1):
    spaces = size - i - 1
    stars = 2 * i + 1
    print(" " * spaces + "*" * stars)