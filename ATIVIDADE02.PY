# Número secreto definido no código
numero_secreto = 42

# Laço de repetição até o usuário acertar
while True:
    # Solicita ao usuário um palpite
    palpite = int(input("Tente adivinhar o número secreto: "))

    # Verifica se o palpite está correto
    if palpite == numero_secreto:
        print("Parabéns! Você acertou o número secreto!")
        break  # Encerra o jogo quando o usuário acerta
    elif palpite < numero_secreto:
        print("O seu palpite é muito baixo. Tente novamente!")
    else:
        print("O seu palpite é muito alto. Tente novamente!")