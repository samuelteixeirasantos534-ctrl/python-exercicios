usuarios = []

while True:
    nome = input('digite seu nome, ou sair:  ')

    if nome == 'sair':
        print('vc esta saindo!! ... ')
        break

    usuarios.append(nome)

    print(usuarios)