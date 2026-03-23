# CALCULADORA DE DESCONTO PROGRESSIVO

valor = float(input("Valor da compra: R$ "))
vip = input("Cliente VIP? (sim/não): ")

if valor <= 100:
    desconto = 0
elif valor <= 300:
    desconto = valor * 0.10
elif valor <= 500:
    desconto = valor * 0.15
else:
    desconto = valor * 0.20

if vip == "sim":
    desconto_vip = valor * 0.05
else:
    desconto_vip = 0

valor_final = valor - desconto - desconto_vip

print(f"\nValor original: R$ {valor:.2f}")
print(f"Desconto:       R$ {desconto:.2f}")
print(f"Desconto VIP:   R$ {desconto_vip:.2f}")
print(f"Valor final:    R$ {valor_final:.2f}")