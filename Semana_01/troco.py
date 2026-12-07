# Desafio 1 — Calculadora de troco
valor_compra = float(input("Valor da compra (R$): "))
valor_pago = float(input("Valor pago (R$): "))

troco = valor_pago - valor_compra

print(f"Compra: R$ {valor_compra:.2f} | Pago: R$ {valor_pago:.2f}")
print(f"Troco: R$ {troco:.2f}")
