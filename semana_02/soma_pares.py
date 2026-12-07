limite = int(input("Somar os pares de 1 até: "))

soma_pares = 0
for numero in range(2, limite + 1, 2):
    soma_pares += numero

print(f"Soma dos pares de 1 a {limite}: {soma_pares}")