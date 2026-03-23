# CALCULADORA DE IMPOSTO DE RENDA 2025

salario    = float(input("Salário bruto: R$ "))
dependentes = int(input("Número de dependentes: "))
pensao     = float(input("Pensão alimentícia: R$ "))
idoso      = input("Tem 65 anos ou mais? (sim/não): ").lower() == "sim"

# ── ETAPA 1: INSS progressivo ──
def calcula_inss(s):
    inss = 0
    faixas = [0, 0, 0, 0]

    faixas[0] = min(s, 1518.00) * 0.075
    if s > 1518.00:
        faixas[1] = (min(s, 2793.88) - 1518.00) * 0.09
    if s > 2793.88:
        faixas[2] = (min(s, 4190.83) - 2793.88) * 0.12
    if s > 4190.83:
        faixas[3] = (min(s, 8157.41) - 4190.83) * 0.14

    return faixas

faixas_inss = calcula_inss(salario)
total_inss  = sum(faixas_inss)

# ── ETAPA 2: Base de cálculo IR ──
ded_dependentes = dependentes * 189.59
ded_idoso       = 1903.98 if idoso else 0
base_ir         = salario - total_inss - ded_dependentes - pensao - ded_idoso

# ── ETAPA 3: IR progressivo ──
def calcula_ir(b):
    faixas = [0, 0, 0, 0, 0]

    if b > 2259.20:
        faixas[1] = (min(b, 2826.65) - 2259.20) * 0.075
    if b > 2826.65:
        faixas[2] = (min(b, 3751.05) - 2826.65) * 0.15
    if b > 3751.05:
        faixas[3] = (min(b, 4664.68) - 3751.05) * 0.225
    if b > 4664.68:
        faixas[4] = (b - 4664.68) * 0.275

    return faixas

faixas_ir = calcula_ir(max(base_ir, 0))
total_ir  = sum(faixas_ir)

liquido = salario - total_inss - total_ir

# ── EXIBIÇÃO ──
print("\n====================================")
print("  CONTRACHEQUE — Cálculo de IR")
print("====================================")
print(f"Salário bruto:         R$ {salario:>10.2f}")
print(f"\n(-) INSS:              R$ {total_inss:>10.2f}")
print(f"    Faixa 7.5%:        R$ {faixas_inss[0]:>10.2f}")
print(f"    Faixa 9%:          R$ {faixas_inss[1]:>10.2f}")
print(f"    Faixa 12%:         R$ {faixas_inss[2]:>10.2f}")
print(f"    Faixa 14%:         R$ {faixas_inss[3]:>10.2f}")
print(f"\n(-) Dependentes ({dependentes}):   R$ {ded_dependentes:>10.2f}")
print(f"(-) Pensão:            R$ {pensao:>10.2f}")
print(f"(-) Isenção 65+:       R$ {ded_idoso:>10.2f}")
print(f"\nBase de cálculo IR:    R$ {max(base_ir,0):>10.2f}")
print(f"\n(-) IR:                R$ {total_ir:>10.2f}")
print(f"    Faixa isenta:      R$ {faixas_ir[0]:>10.2f}")
print(f"    Faixa 7.5%:        R$ {faixas_ir[1]:>10.2f}")
print(f"    Faixa 15%:         R$ {faixas_ir[2]:>10.2f}")
print(f"    Faixa 22.5%:       R$ {faixas_ir[3]:>10.2f}")
print(f"    Faixa 27.5%:       R$ {faixas_ir[4]:>10.2f}")
print("\n====================================")
print(f"Salário líquido:       R$ {liquido:>10.2f}")
print("====================================")