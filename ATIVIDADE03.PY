# Lista de notas
notas = [8.5, 9.0, 6.5, 10.0, 7.5]

# Variável para somar as notas
soma = 0

# Percorre a lista somando cada nota
for nota in notas:
    soma += nota

# Calcula a média
media = soma / len(notas)

# Exibe resultados
print("Soma das notas:", soma)
print("Média da turma:", media)