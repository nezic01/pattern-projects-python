n = input("Unesi broj: ")
y =int(n)
def printaj_pola_piramide(y):
    for i in range(1,y+1):
        for l in range (1,i+1):
            print("*",end="")
        print("")

printaj_pola_piramide(y)
