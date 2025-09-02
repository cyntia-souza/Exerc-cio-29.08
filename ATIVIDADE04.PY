# Lista para armazenar as idades
idades = []

while True:
    idade = int(input("Digite uma idade (ou -1 para sair): "))
    
    if idade == -1:  # condição de parada
        break
    
    idades.append(idade)  # adiciona idade na lista

# Conta quantas idades são maiores ou iguais a 18
maiores = 0
for idade in idades:
    if idade >= 18:
        maiores += 1

# Resultados
print("Idades digitadas:", idades)
print("Quantidade de maiores de idade:", maiores)