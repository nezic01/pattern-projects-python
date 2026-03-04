# Rjesenje 2.3.1 

velicina_baze = int(input("Kolika je baza piramide >> "))
lista_baze = list(range(1, velicina_baze + 1))

def nacrtaj_pola_piramide(lista_baze):
    if len(lista_baze) == 0:
        return
    print("*" * int(lista_baze[0]))
    lista_baze.pop(0)
    nacrtaj_pola_piramide(lista_baze)

# Rjesenje 2.3.2

def pola_piramide(velicina_baze):
    for numerator in range(0, velicina_baze):
        print("*" * (numerator + 1))

print("<---------- Prva piramida ---------->")
nacrtaj_pola_piramide(lista_baze)
print("<---------- Druga piramida ---------->")
pola_piramide(velicina_baze)