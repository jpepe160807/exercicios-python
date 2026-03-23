# SIMULADOR DE CAIXA ELETRÔNICO

valor = int(input("Valor do saque: R$ "))

if valor <= 0:
    print("Valor inválido")
elif valor % 10 != 0:
    print("O valor precisa ser múltiplo de 10")
else:
    print("\nCédulas:")

    for cedula in [200, 100, 50, 20, 10]:
        quantidade = valor // cedula
        if quantidade > 0:
            print(f"  R$ {cedula}: {quantidade} cédula(s)")
        valor = valor % cedula