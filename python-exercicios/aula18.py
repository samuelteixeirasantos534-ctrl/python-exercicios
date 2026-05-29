# sistema de cadastro 
usuarios = []

while True:
    nome = input('digite seu nome: ')

    if nome == 'sair':  
        break

idade = int(input('digite sua idade: '))

usuario = {
    'nome': nome,
    'idade': idade
}

usuarios.append(usuario)

for usuario in usuarios:
    print(usuario['nome'], 'tem', usuario['idade'], 'anos')