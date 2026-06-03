# Cofre
import time

while True:

    cofre = int(input("\nInsira a senha do cofre: "))

    if cofre == int(8472):
        print("Acesso liberado.")
        break

    
    else:
        print("Acesso negado.")
        time.sleep(2)