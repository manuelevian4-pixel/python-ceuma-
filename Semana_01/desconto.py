# Desafio 5 — Calculadora de desconto
preco = float(input("Preço do produto (R$): "))
percentual_desconto = float(input("Desconto (%): "))

valor_desconto = preco * percentual_desconto / 100
preco_final = preco - valor_desconto

print(f"Preço original: R$ {preco:.2f}")
print(f"Desconto: -R$ {valor_desconto:.2f}")
print(f"Preço final: R$ {preco_final:.2f}")