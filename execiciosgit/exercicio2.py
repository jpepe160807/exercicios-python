#2 — Calculadora de IMC: Crie um programa que peça peso (kg) e altura (m), calcule o IMC (peso / altura²) e exiba a classificação: abaixo do peso (< 18.5), peso normal (18.5 - 24.9), sobrepeso (25.0 - 29.9), obesidade (≥ 30.0). Exiba o resultado com 1 casa decimal.


def calcular_imc(peso, altura):
    imc = peso / altura ** 2

    if imc < 18.5:
        return imc, "Abaixo do peso"
    elif imc < 25:
        return imc, "Peso normal"
    elif imc < 30:
        return imc, "Sobrepeso"
    else:
        return imc, "Obesidade"


peso = float(input("Digite seu peso em kg: "))
altura = float(input("Digite sua altura em metros: "))

imc, classificacao = calcular_imc(peso, altura)

print(f"Seu IMC é {imc:.2f} - {classificacao}")

    