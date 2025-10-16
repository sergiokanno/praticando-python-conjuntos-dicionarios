# Criar um programa que:
# - Receba os dados de produtos até que o usuário digite 'sair'
# - Os dados dos produtos são:
#   Nome do Produto
#   Quantidade do Produto
# - Os dados dos produtos estão separados por ", "
# - No final do programa, cadastrar e exibir esses produtos em um dicionário

produtos = {}
while True:
    dados = input("Digite os dados do produto (ou 'sair' para encerrar): ")
    if dados.lower() == 'sair':
        break
    try:
        nome, quantidade = dados.split(", ")
        quantidade = int(quantidade)
        produtos[nome] = quantidade
    except ValueError:
        print("Dados inválidos. Por favor, insira no formato 'Nome, Quantidade'.")

print("Produtos cadastrados:")
for nome, quantidade in produtos.items():
    print(f"{nome}: {quantidade}")
