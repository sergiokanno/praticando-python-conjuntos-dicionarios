# Criar um programa que:
# - Receba os nomes dos convidados até que o usuário digite 'sair'
# - No final mostre a lista de convidados sem repetições

convidados = set()
while True:
    nome = input("Digite o nome do convidado (ou 'sair' para finalizar): ")
    if nome.lower() == 'sair':
        break
    convidados.add(nome)

print("Lista de convidados:")
for convidado in convidados:
    print(convidado)
