# Criar programa que:
# - Solicite duas listas de permissões
# - As permissões em cada lista estão separadas por ", "
# - Verificar se a segunda lista está contida na primeira

# Solicitar as listas de permissões
permissoes_1 = input("Digite as permissões da primeira lista (separadas por ', '): ")
permissoes_2 = input("Digite as permissões da segunda lista (separadas por ', '): ")

# Converter as permissões em listas
lista_1 = permissoes_1.split(", ")
lista_2 = permissoes_2.split(", ")

# Verificar se a segunda lista está contida na primeira
if all(item in lista_1 for item in lista_2):
    print("A segunda lista de permissões está contida na primeira.")
else:
    print("A segunda lista de permissões NÃO está contida na primeira.")
