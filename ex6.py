# Falando o que o programa faz
print("Programa que lê um nome e fala qual palavra aparece primeiro e qual aparece por último")

# Pegando o nome
nome = input("Digite o nome completo: ")

# Separando as palavras do nome para ser possível pegar a primeira e a última
nomes = nome.split()

# Mostrando qual palavra vem primeiro
print(f"O primeiro nome é: {nomes[0]}")

# Mostrando qual sobrenome vem por último
print(f"O último sobrenome é: {nomes[-1]}")