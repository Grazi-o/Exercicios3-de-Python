# Falando o que o programa faz
print("Programa que lê o nome de uma cidade e fala se ela começa com 'Santo'")

# Pegando o nome da cidade
cidade = input("Digite o nome da cidade: ")

# Usando uma condição que mostra se o nome da cidade começa ou não com 'Santo'
if cidade.lower().startswith("santo"):  # .lower() para ignorar maiúsculas/minúsculas
    print("O nome da cidade começa com 'Santo'")
else:
    print("O nome da cidade NÃO começa com 'Santo'")

