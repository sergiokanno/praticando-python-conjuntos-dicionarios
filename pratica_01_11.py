# Criar um programa que:
# - Receba os dados de participantes até que o usuário digite 'sair'
# - Os dados dos participantes são:
#   Nome do participante
#   Idade do participante
# - Os dados dos participantes estão separados por ", "
# - Cadastrar esses participantes em um dicionário
# - No final do programa, exibir os dados dos participantes cadastrados
# - Exibir a quantidade de participantes cadastrados
participantes = {}
while True:
    dados = input("Digite os dados do participante (Nome, Idade) ou 'sair' para encerrar: ")
    if dados.lower() == 'sair':
        break
    try:
        nome, idade = dados.split(", ")
        participantes[nome] = int(idade)
    except ValueError:
        print("Dados inválidos. Por favor, insira no formato 'Nome, Idade'.")

print("\nParticipantes cadastrados:")
for nome, idade in participantes.items():
    print(f"Nome: {nome}, Idade: {idade}")

print(f"\nQuantidade de participantes cadastrados: {len(participantes)}")
