# Falando o que o programa faz
print("Programa que lê um nome e fala se tem o sobrenome 'Silva'")

# Pegando o nome
nome = input("Digite o nome completo: ")

# Usando uma condição para ver se tem ou não o sobrenome 'Silva'
if "silva" in nome.lower():  # .lower() para ignorar maiúsculas/minúsculas
    print("O nome tem 'Silva'")
else:
    print("O nome NÃO tem 'Silva'")