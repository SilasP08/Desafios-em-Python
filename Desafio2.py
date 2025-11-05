# Verificar se um número é um Palindromo

num = int(input("Digite um número: "))
lista_num = []
if num > 0:
    for i in str(num):
        lista_num.append(i)
else:
    print('O número precisa ser positivo')


if lista_num == lista_num[::-1]:
    print(f'O {num} número é um palindromo')
else:
    print(f'O {num} número não é um palindromo')