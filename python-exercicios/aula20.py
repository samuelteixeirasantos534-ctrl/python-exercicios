# criar um sistema com menu
alunos = []

while True:
    print('1 - cadastrar')
    print('2 - listar')
    print('3 - sair')
    opcao = input('escolha uma opçao: ')

    if opcao == '1': #cadastro do aluno 
        nome = input('digite seu nome: ')
        idade = int(input('digite sua idade: '))
        print('vc foi cadastrado!!')

        aluno = { # criando o dicionario onde vai armazenar o nome e a nota do aluno
            'nome': nome,
            'idade': idade
        }
        alunos.append(aluno) # aq vai adicionar mais alunos 

    elif opcao == '2':
        for aluno in alunos:
            print(aluno['nome'], 'tem', aluno['idade'], 'anos')

    elif opcao == '3':
        print('saindo...')
        break   