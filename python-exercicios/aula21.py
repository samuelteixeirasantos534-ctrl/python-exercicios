#? criar um sistema com menu
#  5 - editar aluno
alunos = []

while True:
    print('1 - cadastrar')
    print('2 - listar')
    print('3 - sair')
    print('4 - remover')
    print('5 - editar aluno')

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

    elif opcao == '2': # mostrar os alunos 
        for aluno in alunos:
            print(aluno['nome'], 'tem', aluno['idade'], 'anos')


    elif opcao == '3': # sair do programa 
        print('saindo...')
        break 

    elif opcao == '4': # remover o aluno da lista
          nome_remove = input('qual o usuarios gostaria de remover: ')
          for aluno in alunos:
            if aluno['nome'] == nome_remove:
                alunos.remove(aluno)
                print(alunos)

    elif opcao == '5':
        nome_editar = input('qual aluno vai editar: ')
        for aluno in alunos:
            if aluno['nome'] == nome_editar:
                novo_nome = input('qual o novo nome: ')
                nova_idade = input('qual a nova idade: ')
                aluno['nome']  = novo_nome
                aluno['idade'] = nova_idade
                print('Aluno atualizado!')
                
