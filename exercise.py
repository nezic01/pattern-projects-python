
for l in range(1,9):

    for i in range (1,9):
        if l%2 !=0 and i%2 !=0:
            print("*",end="")
        elif l%2 == 0 and i%2 == 0:
            print("*", end="")
        elif l%2 == 0 and i%2 != 0:
            print(" ", end="")
        else:
            print(" ",end="")
            
        

    print("\n",end="")
    