# Criar um programa que:
# - Solicite o nome de participante, p/ remover do dicionário abaixo:
# participantes = { 
#    "Workshop 1": {"Alice", "Bruno", "Carla", "Diego"}, 
#    "Workshop 2": {"Fernanda", "Gustavo", "Helena"} 
# } 
# - No final do programa, exibir o dicionário atualizado

participantes = { 
    "Workshop 1": {"Alice", "Bruno", "Carla", "Diego"}, 
    "Workshop 2": {"Fernanda", "Gustavo", "Helena"} 
} 

nome = input("Digite o nome do participante a ser removido: ")

for workshop, nomes in participantes.items():
    if nome in nomes:
        nomes.remove(nome)

print("Dicionário atualizado:")
print(participantes)
