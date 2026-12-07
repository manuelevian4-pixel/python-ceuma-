continuar = True
while continuar:
    print("\n1-Somar  2-Subtrair  3-Multiplicar  4-Dividir  0-Sair")
    opcao = input("Opção: ").strip()

    if opcao == "0":
        continuar = False
        print("Encerrando a calculadora.")
        continue

    numero_a = float(input("Primeiro número: "))
    numero_b = float(input("Segundo número: "))

    match opcao:
        case "1":
            print(f"Resultado: {numero_a + numero_b:.2f}")
        case "2":
            print(f"Resultado: {numero_a - numero_b:.2f}")
        case "3":
            print(f"Resultado: {numero_a * numero_b:.2f}")
        case "4":
            if numero_b == 0:
                print("Não é possível dividir por zero.")
            else:
                print(f"Resultado: {numero_a / numero_b:.2f}")
        case _:
            print("Opção inválida.")