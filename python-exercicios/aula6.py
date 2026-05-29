# criar um jogo 
#primeiro criar uma variavel do numero segredo
numero_segreto = 7 

chute = int(input('advinhe o numero: '))
# a vareavel 'chute', for igual ao numero segreto entt ele acertou do contrario ele errou 
if chute == numero_segreto:
    print('vc acertou!')
else:
    print('vc errou!')
