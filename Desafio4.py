# Média de Notas

nome = str(input("Digite um nome: "))
nota = int(input('Digite a 1° nota do aluno: '))
nota2 = int(input("Digite a 2° nota do aluno: "))
nota3 = int(input('Digite a 3° nota do aluno: '))
lista_nota = [nota, nota2, nota3]
media = sum(lista_nota)/ len(lista_nota)

if media >= 7:
    print(f'Aluno {nome}')
    print(f'Notas do aluno: {lista_nota}')
    print(f'Media do aluno: {media:.2f}\n Situação do aluno: Aprovado')
elif media >= 5:
    print(f'Aluno {nome}')
    print(f'Notas do aluno: {lista_nota}')
    print(f'Media do aluno: {media:.2f}\n Situação do aluno: Recuperação')
else:
    print(f'Aluno {nome}')
    print(f'Notas do aluno: {lista_nota}')
    print(f'Media do aluno: {media:.2f}\n Situação do aluno: Reprovado')