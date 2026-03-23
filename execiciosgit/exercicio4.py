
#      CLASSIFICADOR DE TRIÂNGULOS

print("   CLASSIFICADOR DE TRIÂNGULOS")

a = float(input("Digite o lado A: "))
b = float(input("Digite o lado B: "))
c = float(input("Digite o lado C: "))

combinacao1 = a + b > c
combinacao2 = a + c > b
combinacao3 = b + c > a

if combinacao1 and combinacao2 and combinacao3:
    print("\n✔ Triângulo válido!")

    if a == b and b == c:
        print("Tipo: Equilátero (3 lados iguais)")

    elif a == b or a == c or b == c:
        print("Tipo: Isósceles (2 lados iguais)")

    else:
        print("Tipo: Escaleno (3 lados diferentes)")

else:
    print("\nNão forma triângulo")