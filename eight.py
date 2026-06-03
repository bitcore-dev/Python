# Loja de Poções


# Preço das poções
poção_vida = 10
poção_mana = 15
poção_força = 25

# Moedas 
moedas = int(input("Quantas moedas você possui? "))

print("\n+=== LOJA DE POÇÕES ===+")
print("1 - Poção de Vida -", poção_vida, "moedas")
print("2 - Poção de Mana -", poção_mana, "moedas")
print("3 - Poção de Força -", poção_força, "moedas")

escolha = input("\nQual poção deseja comprar? (Número): ")

if escolha == "1":

    if moedas >= poção_vida:
        print("Você comprou uma Poção de Vida!")
    else:
        print("Moedas insuficientes!")

elif escolha == "2":

    if moedas >= poção_mana:
        print("Você comprou uma Poção de Mana!")
    else:
        print("Moedas insuficientes!")

elif escolha == "3":
    
    if moedas >= poção_força:
        print("Você comprou uma Poção de Força!")
    else:
        print("Moedas insuficientes!")


else:
    print("Poção inexistente.")
