import time

moedas = int(input("Quantas moedas você possui? "))

pocao_vida = 10
pocao_mana = 15
pocao_forca = 25

print("\n=== LOJA DE POÇÕES ===")
print("1 - Poção de Vida -", pocao_vida, "moedas")
print("2 - Poção de Mana -", pocao_mana, "moedas")
print("3 - Poção de Força -", pocao_forca, "moedas")

while True:

    escolha = input("\nQual poção deseja comprar? (Número): ")

    if escolha == "1":

        if moedas >= pocao_vida:
            print("Você comprou uma Poção de Vida!")
            break

        else:
            print("Moedas insuficientes!")
            time.sleep(1.5)

    elif escolha == "2":

        if moedas >= pocao_mana:
            print("Você comprou uma Poção de Mana!")
            break

        else:
            print("Moedas insuficientes!")
            time.sleep(1.5)

    elif escolha == "3":

        if moedas >= pocao_forca:
            print("Você comprou uma Poção de Força!")
            break

        else:
            print("Moedas insuficientes!")
            time.sleep(1.5)

    else:
        print("Poção inexistente.")
        time.sleep(1.5)