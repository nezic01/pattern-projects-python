
# y - visina(height)
# x - duzina(width)

for y in range(0, 8):
    for x in range(0, 8):
        if y % 2 == 0 and x % 2 == 0:
            print(end="*")
        elif y % 2 != 0 and x % 2 != 0:
            print(end="*")
        else:
            print(end=" ")
    print("")
