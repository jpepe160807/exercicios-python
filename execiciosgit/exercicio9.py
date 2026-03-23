import random

# PEDRA, PAPEL, TESOURA, LAGARTO, SPOCK

opcoes = {1: "Pedra", 2: "Papel", 3: "Tesoura", 4: "Lagarto", 5: "Spock"}

# vitorias[atacante][derrotado] = "motivo"
vitorias = {
    "Tesoura": {"Papel": "Tesoura corta Papel",     "Lagarto": "Tesoura decapita Lagarto"},
    "Papel":   {"Pedra": "Papel cobre Pedra",        "Spock":   "Papel refuta Spock"},
    "Pedra":   {"Tesoura": "Pedra quebra Tesoura",   "Lagarto": "Pedra esmaga Lagarto"},
    "Lagarto": {"Spock":   "Lagarto envenena Spock", "Papel":   "Lagarto come Papel"},
    "Spock":   {"Tesoura": "Spock derrete Tesoura",  "Pedra":   "Spock vaporiza Pedra"},
}

print("1-Pedra  2-Papel  3-Tesoura  4-Lagarto  5-Spock")
jogador = int(input("Sua escolha: "))

if jogador < 1 or jogador > 5:
    print("Opção inválida")
else:
    computador = random.randint(1, 5)

    escolha_jogador = opcoes[jogador]
    escolha_computador = opcoes[computador]

    print(f"\nVocê: {escolha_jogador} | Computador: {escolha_computador}")

    if jogador == computador:
        print("Empate!")
    elif escolha_computador in vitorias[escolha_jogador]:
        print(f"Você ganhou! {vitorias[escolha_jogador][escolha_computador]}")
    else:
        print(f"Você perdeu! {vitorias[escolha_computador][escolha_jogador]}")