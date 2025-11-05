# Soma do pares consecutivos de um número

numero = []
i = int
num = int(input("Digite um número: "))
resultado = 0
if num > 0:
  for i in range(1,num+1):
      pares = 2 * i
      resultado += pares
      numero.append(str(pares))

      print(" + ".join(numero), "=", resultado)
else:
  print('O numero deve ser positivo')

