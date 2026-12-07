nota = float(input("Digite uma nota entre 0 e 10: "))

while nota < 0 or nota > 10:
    print("Erro! Nota inválida.")
    nota = float(input("Digite novamente: "))

print(f"Nota gravada com sucesso: {nota}")