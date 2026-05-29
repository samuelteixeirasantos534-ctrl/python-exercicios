#nessa aula vou criar um sistemas de notas 
alunos = []

while True:
    encerrando = input('digite SAIR para encerar o programa ou ENTER opra continuar!!')

    if encerrando == 'sair':
        print('encerrando o programa...')
        break

    nome = input('digite seu nome: ')

    nota = int(input('digite sua nota: '))

    aluno = { # criando o dicionario onde vai armazenar o nome e a nota do aluno
        'nome': nome,
        'nota': nota
    }

    alunos.append(aluno) # aq vai adicionar mais alunos 

    for aluno in alunos:
        print(aluno['nome'], 'tirou', aluno['nota'])

    if aluno['nota'] >=7:
        print('aprovado!')

    else:
        print('reprovado!')