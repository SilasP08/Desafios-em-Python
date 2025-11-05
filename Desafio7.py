# Listagem de números pares ou impares

impares = []
pares = []
num = int
todos_num = []

for i in range(5):
    num = int(input(f"Digite o número: "))
    todos_num.append(num)
    if num % 2 == 0:
      pares.append(num)
    else:
      impares.append(num)
print("Os numero são: ", ", ".join(map(str, todos_num)))
print("Numeros pares: ", ", ".join(map(str, pares)))
print("Numeros impares: ",  ", ".join(map(str, impares)))