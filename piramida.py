broj = int(input("Unesi neparan broj >> "))
broj_redova = int(broj/2 + 1)

def napravi_piramidu(broj, broj_redova):
    for x in range(1, broj_redova + 1):
        for y in range(broj - x , 1, -1):
            print(" ", end="")
        for z in range(0, x):
            print("*", end="")
        for t in range(x, 1, -1):
            print("*", end="")
        print("")

napravi_piramidu(broj, broj_redova)