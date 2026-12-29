import random

numero_secreto = random.randint(1, 10)
palpite = int(input("Adivinhe o número entre 1 e 10: "))

if palpite == numero_secreto:
    print("Parabéns! Você acertou!")
else:
    print(f"Não foi dessa vez. O número era {numero_secreto}.")
