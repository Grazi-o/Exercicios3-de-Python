# Falando o que o programa faz
print("Programa que mostra jeitos diferentes de um nome")

# Pegando o nome
nome = input("Digite o nome: ")

# Mostrando o nome com as letras maiúsculas utilizando .upper()
print(f"O nome todo em maiúsculo fica: {nome.upper()}")

# Mostrando o nome com as letras maiúsculas utilizando .lower()
print(f"O nome todo em minúsculo fica: {nome.lower()}", )

# Mostrando quantas letras tem utilizando
print(f"O nome tem: {len(nome)} letras")

# Mostrando quantas letras tem utilizando .split()[0]  *Obs: o '[0]' mostra que a palavra que vai ser contada será a primeira
print(f"O primeiro nome tem: {len(nome.split()[0])} letras")