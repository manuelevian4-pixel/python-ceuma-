print("1 - Maratona Completa (42 km)")
print("2 - Meia Maratona (21 km)")
print("3 - Corrida de 5 km")
opcao = int(input("Escolha a prova: "))

match opcao:
    case 1:
        prova = "Maratona Completa"
    case 2:
        prova = "Meia Maratona"
    case 3:
        prova = "Corrida de 5 km"
    case _:
        prova = "Opção inválida"

print(f"Inscrição: {prova}")