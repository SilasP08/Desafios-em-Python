# Sorteio de um número e tentar acertar

import random
num = int

dificuldade = input("Digite a dificuldade: 1-facil, 2-medio, 3-dificil")

if dificuldade == "1":
  sorteio = random.randint(1, 10)
  print("Dificuldade facil")
  print("O números pode ser de 1 a 10")
  print("Você tera 5 tentativas")
  for i in range(5):
    num = int(input("Digite um numero: "))
    if num > sorteio:
      print("O número é menor")
    elif num < sorteio:
      print("O número é maior")
    else:
      print("Você acertou")
      break
  else:
    print(f"Você perdeu \nO número era: {sorteio}")
elif dificuldade == "2":
  sorteio = random.randint(1, 100)
  print("Dificudade média")
  print("O número pode ser de 1 a 100")
  print("Você tera 10 tentativas")
  for i in range(10):
      num = int(input("Digite um numero: "))
      if num > sorteio:
        print("O número é menor")
      elif num < sorteio:
        print("O número é maior")
      else:
        print("Você acertou")
        break
  else:
    print(f"Você perdeu \nO número era: {sorteio}")
elif dificuldade == "3":
  sorteio = random.randint(1, 1000)
  print("Dificuldade difícil")
  print("O número pode ser de 1 a 1000")
  print("Você tera 20 tentativas")
  for i in range(20):
    num = int(input("Digite um numero: "))
    if num > sorteio:
      print("O número é menor")
    elif num < sorteio:
      print("O número é maior")
    else:
      print("Você acertou")
      break
  else:
    print(f"Você perdeu \nO número era: {sorteio}")