
# h - visina
# l - duzina 
for h in range(1,9):
    for l in range (1,9):
        if h%2 !=0 and l%2 !=0:
            print("*",end="")
        elif h%2 == 0 and l%2 == 0:
            print("*", end="")
        else:
            print(" ",end="")
    print("\n",end="")
    
