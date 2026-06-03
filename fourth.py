print("Você encontrou um dragão!")

escolha = input("Lutar ou fugir? ")

print(repr(escolha))  # mostra exatamente o que foi digitado

if escolha.lower() == "lutar":
    print("A luta vai começar!")
else:
    print("Você fugiu!")