nome = input("Digite seu nome: ")

nomes_autorizados = ["arthur", "raphael", "maria"]

if nome.lower() in nomes_autorizados: 
    print("Bem-vindo ao castelo!")

else:
    print("Você não está na lista.")