# Criar programa que:
# - Solicite duas listas de produtos
# - Os produtos em cada lista estão separados por ", "
# - Exibir quais itens apareceram nas duas listas
# - Exibir quais itens são exclusivos da primeira lista
# - Exibir quais itens são exclusivos da segunda lista

# Solicitar as duas listas de produtos
lista1 = input("Digite os produtos da primeira lista, separados por ', ': ").split(", ")
lista2 = input("Digite os produtos da segunda lista, separados por ', ': ").split(", ")

# Converter as listas em conjuntos para facilitar a comparação
conjunto1 = set(lista1)
conjunto2 = set(lista2)

# Itens que aparecem nas duas listas
itens_comuns = conjunto1.intersection(conjunto2)
print("Itens que apareceram nas duas listas:", itens_comuns)

# Itens exclusivos da primeira lista
itens_exclusivos_lista1 = conjunto1 - conjunto2
print("Itens exclusivos da primeira lista:", itens_exclusivos_lista1)

# Itens exclusivos da segunda lista
itens_exclusivos_lista2 = conjunto2 - conjunto1
print("Itens exclusivos da segunda lista:", itens_exclusivos_lista2)
