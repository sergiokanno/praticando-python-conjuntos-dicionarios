# Criar programa que:
# - Solicite duas listas de tarefas
# - As tarefas em cada lista estão separadas por ", "
# - Unificar as duas listas, eliminando as duplicidades 
# - Remover da lista unificada, tarefa informada pelo usuário
# - Exibir a lista final de tarefas em ordem alfabética

lista1 = input("Digite a primeira lista de tarefas, separadas por vírgula: ").split(", ")
lista2 = input("Digite a segunda lista de tarefas, separadas por vírgula: ").split(", ")
tarefas_unificadas = set(lista1 + lista2)
tarefa_remover = input("Digite a tarefa que deseja remover da lista unificada: ")
tarefas_unificadas.discard(tarefa_remover)
lista_final = sorted(tarefas_unificadas)
print("Lista final de tarefas em ordem alfabética:")
for tarefa in lista_final:
    print("-", tarefa)
