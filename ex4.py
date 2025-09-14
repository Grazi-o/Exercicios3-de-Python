# Falando o que o programa faz
print("Programa que lê uma frase e fala quantas letras tem na frase, qual palavra aparece primeiro e qual aparece por último")

# Pegando a frase
frase = input("Digite uma frase: ")

# Separando as palavras da frase para ser possível pegar a primeira e a última palavra
palavras = frase.split()

# Mostrando quantas letras tem utilizando len()
print(f"A frase tem: {len(palavras)} letras")

# Mostrando qual palavra vem primeiro
print(f"A primeira palavra é: {palavras[0]}")

# Mostrando qual palavra vem por último
print(f"A última palavra é: {palavras[-1]}")