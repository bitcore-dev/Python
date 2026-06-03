print("\nVocê encontrou um dragão!")

lutar = input("Lutar ou fugir? ")

if lutar.lower() == "lutar":
    venceu = input("Você derrotou o dragão! \nAbrir baú? ")
    if venceu.lower() == "abrir" or "sim":
        print("Você coletou 100 de ouro!")
    else:
        print("Você foi embora.")

else:
    print("Você fugiu!")

    