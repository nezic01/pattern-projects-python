def make_pyramid(base_size):
    for i in range(1, base_size + 1):
        if i % 2 == 0:
            pass
        else:
            for z in range(int((base_size-i)/2) + 1, 1, -1):
                print(" ", end="") 
            for y in range(1, i + 1):
                print("*", end="")
            print("")


make_pyramid(7)