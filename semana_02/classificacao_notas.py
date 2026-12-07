nota_1 = float(input("Nota 1: "))
nota_2 = float(input("Nota 2: "))
media = (nota_1 + nota_2) / 2

if media >= 7.0:
    situacao = "APROVADO"
elif media >= 5.0:
    situacao = "RECUPERAÇÃO"
else:
    situacao = "REPROVADO"

print(f"Média: {media:.2f} -> {situacao}")