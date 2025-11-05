# cadastro_alunos.py

def menu():
    print("\n" + "-" * 40)
    print("    Sistema de Cadastro de Alunos")
    print("-" * 40)

def leia_float(prompt):
    """Lê um float com tratamento de erro."""
    while True:
        try:
            valor = float(input(prompt))
            return valor
        except ValueError:
            print("Entrada inválida. Digite um número (ex: 7 ou 6.5).")

def cadastrar_aluno():
    """Cadastra um aluno e retorna um dicionário com nome, notas e média."""
    nome = input("Nome do aluno: ").strip()
    if nome == "":
        print("Nome não pode ficar vazio. Cadastro cancelado.")
        return None

    notas = []
    for i in range(1, 4):
        nota = leia_float(f"Digite a {i}ª nota (0 - 10): ")
        # opcional: validar intervalo 0-10
        while nota < 0 or nota > 10:
            print("Nota inválida. Informe um valor entre 0 e 10.")
            nota = leia_float(f"Digite a {i}ª nota (0 - 10): ")
        notas.append(nota)

    media = round(sum(notas) / len(notas), 2)
    aluno = {"nome": nome, "notas": notas, "media": media}
    return aluno

def listar_alunos(alunos):
    """Mostra todos os alunos com suas médias."""
    if not alunos:
        print("Nenhum aluno cadastrado ainda.")
        return

    print("\nAlunos cadastrados:")
    print("-" * 40)
    for idx, a in enumerate(alunos, start=1):
        print(f"{idx} - {a['nome']} (média: {a['media']:.2f})")
    print("-" * 40)

def mostrar_detalhes(alunos):
    """Permite ao usuário escolher um aluno e ver as notas detalhadas."""
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return

    listar_alunos(alunos)
    while True:
        try:
            escolha = int(input("Digite o número do aluno para ver as notas (0 para voltar): "))
            if escolha == 0:
                return
            if 1 <= escolha <= len(alunos):
                a = alunos[escolha - 1]
                print(f"\nNotas de {a['nome']}: {a['notas']}")
                print(f"Média: {a['media']:.2f}\n")
                return
            else:
                print("Número fora do intervalo. Tente novamente.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

def main():
    alunos = []
    menu()

    while True:
        print("\nO que deseja fazer?")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos (com médias)")
        print("3 - Ver notas de um aluno")
        print("4 - Sair")
        opc = input("Escolha (1/2/3/4): ").strip()

        if opc == "1":
            aluno = cadastrar_aluno()
            if aluno:
                alunos.append(aluno)
                print(f"Aluno '{aluno['nome']}' cadastrado com média {aluno['media']:.2f}.")
        elif opc == "2":
            listar_alunos(alunos)
        elif opc == "3":
            mostrar_detalhes(alunos)
        elif opc == "4":
            print("Obrigado por usar o sistema. Até mais!")
            break
        else:
            print("Opção inválida. Digite 1, 2, 3 ou 4.")

if __name__ == "__main__":
    main()