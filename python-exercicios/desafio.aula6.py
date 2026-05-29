numero_segreto = 7

while True: # um lopp infinito 
    chute = int(input("adivinhe o numero: "))
    
    if chute == numero_segreto:
        print('acertou em cheio ')
        break # para parar o loop 

    if chute > numero_segreto: # dicas de jogo
        print('chutou alto')
    
    elif chute < numero_segreto: # dicas de jogo 
        print('muito baixo')

    else:
        print('vc errou ')