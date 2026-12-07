numero = int(input("Tabuada de qual número? "))

for multiplicador in range(1, 11):
    print(f"{numero} x {multiplicador:2d} = {numero * multiplicador}")