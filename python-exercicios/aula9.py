# atividade 9, importando uma biblioteca 
import random

# gerando um numero ''aleatorio ' entre 1 a 10
numero_secreto = random.randint(1,10)
tentativas  = 0
acertou = False #verifica se o jogador errou 

while tentativas < 5:

    chute = int(input('adivinhe um numero entre (1 e 10): '))
    print( '\n') # pular linha
    tentativas += 1

    if chute == numero_secreto:
        print('vc acertou em', tentativas, 'tentativas!!')
        print('FIM DE JOGO!!')
        acertou = True # verifica se o jogadopr acetou 
        break

    elif chute > numero_secreto:    
        print('muito auto !!')
        print( '\n')

    else:
        print ('muito baixo!!')
        print( '\n')


if not acertou:
    print('game over! o numero era ', numero_secreto) #mostra a mensagem "game ouver" que o jogaddor perdeu e mostra a resposta  