# Loteria Digital Simples

import random
random.sample(range(1, 20), 5)

num_escolhidos = []
num_sorteados = random.sample(range(1, 20), 5)

for i in range(5):
  num = int(input("Digigte um número: "))
  num_escolhidos.append(num)
  if num > 20:
    print("Esse número está fora do range de números. \nOnde o limete é 20")



acertos = set(num_escolhidos) & set(num_sorteados)
if len(acertos) == 5:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Você acertou todos os números!")
elif len(acertos) == 4:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Você acertou 4 números, foi quase!")
elif len(acertos)  == 3:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Você acertou 3 números, faltou um pouco!")
elif len(acertos) == 2:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Você acertou 2 números, passou um pouco longe!")
elif len(acertos) == 1:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Você acertou 1 números, quase que você não consegue!")
else:
  print(f"Esses são os números sorteados: {num_sorteados}")
  print(f"Esses são os números escolhidos: {num_escolhidos}")
  print("Infelizmente você errou!")
