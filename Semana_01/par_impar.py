# Desafio 3 — Par ou ímpar
# Resto 0 = par, resto 1 = ímpar.
# Como o if só aparece na Semana 2, o resto vira o índice da lista.
numero = int(input("Digite um número inteiro: "))

resto = numero % 2
classificacao = ["par", "ímpar"][resto]

print(f"O número {numero} é {classificacao}")