
#        CONVERSOR DE MOEDAS

# Taxas de conversão (Real para outras moedas)
DOLAR = 0.18
EURO = 0.17
LIBRA = 0.14

# menu de opções
print("1 - Real → Dólar")
print("2 - Real → Euro")
print("3 - Real → Libra")

opcao = input("Escolha uma opção: ")

if opcao != "1" and opcao != "2" and opcao != "3":
    print("Opção inválida")
else:
    valor = float(input("Digite o valor em reais: R$ "))

    
    if valor < 0:
        print("Valor inválido")
    else:
        if opcao == "1":
            resultado = valor * DOLAR
            print(f"\nR$ {valor:.2f} = US$ {resultado:.2f}")

        elif opcao == "2":
            resultado = valor * EURO
            print(f"\nR$ {valor:.2f} = € {resultado:.2f}")

        elif opcao == "3":
            resultado = valor * LIBRA
            print(f"\nR$ {valor:.2f} = £ {resultado:.2f}")