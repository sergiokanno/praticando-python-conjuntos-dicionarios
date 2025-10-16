# Criar um programa que: 
# - Solicite o nome do produto e a nova quantidade, p/ atualização do dicionário abaixo:
#   estoque = {
#      "Caderno universitário": 50,
#      "Caneta azul": 120,
#      "Borracha branca": 30
#   }
# - No final do programa, exibir o dicionário atualizado

estoque = {
   "Caderno universitário": 50,
   "Caneta azul": 120,
   "Borracha branca": 30
}

produto = input("Digite o nome do produto a ser atualizado: ")
nova_quantidade = int(input("Digite a nova quantidade: "))

estoque[produto] = nova_quantidade

print("Estoque atualizado:")
for item, quantidade in estoque.items():
    print(f"{item}: {quantidade}")
