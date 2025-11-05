# Tabuada

num = int(input("Digite um número: "))
ate_num = int(input("Até qual número vai a tabuada: "))

if num > 0:
    print(f"Essa é tabuda do número {num}")
    for i in range(1, ate_num + 1):
        tabuda = num * i
        print(f"{num} x {i} = {tabuda}")
else:
    print("O número precisa ser um positivo")

