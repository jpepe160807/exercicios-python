#1 - Verificador de Idade: Crie um programa que peça a idade do usuário e exiba se ele é criança (0-11), adolescente (12-17), adulto (18-59) ou idoso (60+). Se a idade for negativa ou maior que 120, exiba "Idade inválida".

# Saída esperada:
# Idade 5   → Criança
# Idade 15  → Adolescente
# Idade 25  → Adulto
# Idade 70  → Idoso
# Idade -3  → Idade inválida
# Idade 150 → Idade inválida

def definidor_de_idade(idade_em_anos: int):
    idade_em_anos = int(idade_em_anos)

    categoria = 'Idoso'
    if idade_em_anos < 0 or idade_em_anos > 120:
        categoria = 'Idade Invalida'
    elif idade_em_anos <= 11:
        categoria = 'Criança'
    elif idade_em_anos <= 17:
        categoria = 'Adolescente'
    elif idade_em_anos <= 59:
        categoria = 'Adulto'
    

    print(f"Você tem {idade_em_anos} anos e é considerado um {categoria}")
    return categoria
idade = int(input("Digite sua idade: "))
out_categoria = definidor_de_idade(idade)
    
    



        

