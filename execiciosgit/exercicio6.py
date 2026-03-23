# VERIFICADOR DE DATA E ANO BISSEXTO

dia = int(input("Dia: "))
mes = int(input("Mês: "))
ano = int(input("Ano: "))

if mes < 1 or mes > 12:
    print("Mês inválido")
else:
   
    if ano % 400 == 0:
        bissexto = True
    elif ano % 100 == 0:
        bissexto = False
    elif ano % 4 == 0:
        bissexto = True
    else:
        bissexto = False

    if mes == 2:
        if bissexto:
            max_dias = 29
        else:
            max_dias = 28
    elif mes in [4, 6, 9, 11]:
        max_dias = 30
    else:
        max_dias = 31

    
    if dia < 1 or dia > max_dias:
        print(f"Dia inválido para o mês {mes} (máximo: {max_dias} dias)")
    else:
        if bissexto:
            print(f"\n{ano} é bissexto")
        else:
            print(f"\n{ano} não é bissexto")

        print(f"Data válida: {dia:02d}/{mes:02d}/{ano}")