# Soma do digitos de um número

num = int(input("Digite um número inteiro positivo: "))

if num <= 0:
    print("Por favor, digite um número positivo.")
else:
    soma = 0
    for digito in str(num):
        soma += int(digito)

    print(f"A soma dos dígitos de {num} é: {soma}")
