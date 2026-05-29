# jogo de adivinhacao

#numero secreto, a variavel onde esta o numero escolhido 
numero_secreto = 7

#tentavias e a variavel de memoria q vai mostrar quanto erros ou acertos vc precisou 
tentativas = 0

#wille true, pra deixar o jogo em loop
while True: 
    chute = int(input('adivinhe o numero : '))
    
    #aq a variavel onde pra somar com o valor atual 
    tentativas += 1

    if chute == numero_secreto:
        print('vc acertou em! ', tentativas, 'tentativas!')

    if chute == numero_secreto:
        print('fim de jogo!')
        break
    
    elif chute > numero_secreto: 
        print('muito alto!')

    else:
        print('muito baixo!')
