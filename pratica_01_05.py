# criar um programa que receba dois textos e 
# exiba o conjunto de palavras comuns entre eles.
# - ignorar maiúsculas e minúsculas

def palavras_comuns(texto1, texto2):
    # Transformar os textos em conjuntos de palavras
    conjunto1 = set(texto1.lower().split())
    conjunto2 = set(texto2.lower().split())
    # Encontrar a interseção dos conjuntos
    comuns = conjunto1.intersection(conjunto2)
    return comuns

# Exemplo de uso
texto1 = input("Digite o primeiro texto: ")
texto2 = input("Digite o segundo texto: ")
print("Palavras comuns:", palavras_comuns(texto1, texto2))
