# Desafio 2 — Conversor de tempo
total_segundos = int(input("Quantidade de segundos: "))

horas = total_segundos // 3600
minutos = (total_segundos % 3600) // 60
segundos = total_segundos % 60

print(f"{total_segundos} segundos = {horas}h {minutos:02d}min {segundos:02d}s")