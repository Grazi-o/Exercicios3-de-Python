# Falando o que o programa faz
print("Programa que lê um número de 0 a 9999 e mostra as unidades, dezenas, centenas e milhar")

# Pegando o número e usando .zfill(4) para completar com zeros à esquerda
numero = input("Digite um número de 0 a 9999: ").zfill(4)

# Mostrando as unidades colocando o [3] para pegar somente o número que esta na 1º casa
print("Unidade:", numero[3])

# Mostrando as dezenas colocando o [2] para pegar somente o número que esta depois da 2º casa
print("Dezena:", numero[2])

# Mostrando as centenas colocando o [1] para pegar somente o número que esta depois da 3º casa
print("Centena:", numero[1])

# Mostrando o milhar colocando o [0] para pegar somente o número que esta depois da 4º casa
print("Milhar:", numero[0])
