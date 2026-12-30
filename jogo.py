import random

numero_secreto = random.randint(1, 10)
max_tentativas = 3
tentativas = 0

print("Adivinhe o número entre 1 e 10. Você tem 3 tentativas!")

while tentativas < max_tentativas:
    entrada = input(f"Tentativa {tentativas + 1}: ")

    try:
        palpite = int(entrada)
    except ValueError:
        print("Digite apenas um número inteiro.")
        continue

    tentativas += 1

    if palpite == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativa(s)!")
        break
    elif palpite < numero_secreto:
        print("O número secreto é MAIOR.")
    else:
        print("O número secreto é MENOR.")
else:
    print(f"Acabaram as tentativas. O número era {numero_secreto}.")
