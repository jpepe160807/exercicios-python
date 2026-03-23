# CALCULADORA DE ESTACIONAMENTO

entrada = int(input("Hora de entrada (0-23): "))
saida = int(input("Hora de saída (0-23): "))
placa = int(input("Último número da placa: "))
dia = input("Dia da semana: ").lower()

if saida <= entrada:
    horas = (24 - entrada) + saida
else:
    horas = saida - entrada

if horas <= 1:
    total = 10
else:
    total = 10 + (horas - 1) * 5

print(f"\nHoras: {horas}h → R$ {total:.2f}")

if entrada >= 22 or entrada < 6:
    adicional = total * 0.50
    total = total + adicional
    print(f"Adicional noturno (50%): + R$ {adicional:.2f}")

if dia == "segunda" and placa % 2 == 0:
    desconto = total * 0.10
    total = total - desconto
    print(f"Desconto placa par (10%): - R$ {desconto:.2f}")

print(f"Total: R$ {total:.2f}")