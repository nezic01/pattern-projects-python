string_number = input("Unesi neparan broj")
number = int(string_number)

for i in range(1,number):
    for j in range (i,number):
        if i%2 ==0:
         print(" ",end="")
    for l in range(1,i):
        
        if i%2 == 0:
         print(" ",end="")
         print("*",end="")
    print()    
    
   