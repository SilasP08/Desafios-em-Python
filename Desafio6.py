# Quantas vogais tem em uma palavra

vogal = []
soma = 0
palavra = input("Dgite um palavra: ")
palavra.lower()
vogais = 'aeiou'
for letra in palavra:
  if letra in vogais:
    soma += 1
    vogal.append(letra)


print(f"Essas são as vogais: {', '.join(vogal)}")
print(f"A soma das vogais é: {soma}")