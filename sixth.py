# Arsenal de armas
import time

print("Preparando arsenal...")
time.sleep(4)

print("Arsenal preparado!")

while True:

    print("Você possui 1 Espada e 1 Arco.")
    
    arma = input("Escolha sua arma: ")

    if arma.lower() == "espada":
        print("Espada equipada.")
        break


    elif arma.lower() == "arco":
        print("Arco equipado.")
        break

    else:
        print("Esta arma não existe neste arsenal.") 
        time.sleep(2)