#TABULEIRO VAZIO
tabuleiro = [" " for i in range(9)] #conta do 0 a 8, ou seja, tem 8 objetos

# FORMA DO TABULEIRO, com cada quadrado sendo um objeto da variavel tabuleiro
def mostrar_tabuleiro():
    print(f'''
    {tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]} 
    ---+---+---
    {tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]}       
    ---+---+---
    {tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}

    ''')

def verificar_vitoria(jogador):
    combinacoes = [
        [0,1,2], [3,4,5], [6,7,8], #linhas
        [0,3,6], [1,4,7], [2,5,8], #colunas
        [0,4,8], [2,4,6]           #diagonais
    ]

    for c in combinacoes: 
        if tabuleiro[c[0]] == tabuleiro[c[1]] == tabuleiro[c[2]] == jogador: # == As tres posicoes dessa combinacao
                                                                             # == sao iguais ao jogador?
            return True
    return False 
### cada c esta percorrendo e verificando as posicao do tabuleiro

def jogo():
    jogador_atual = 'x'

    for rodada in range(9):
        mostrar_tabuleiro()

        posicao = int(input(f'Jogador {jogador_atual}, escolha uma posição (0-8): '))

        if tabuleiro[posicao] != " ":
            print('Posicao ja ocupada! Tente novamente. ')
            continue

        tabuleiro[posicao] = jogador_atual
        
        if verificar_vitoria(jogador_atual):
            mostrar_tabuleiro()
            print(f'PARABENS\n Jogador {jogador_atual} venceu ')
            return
        
        #troca de jogador
        jogador_atual = 'O' if jogador_atual =='x' else 'x'

    mostrar_tabuleiro()
    print('\nDeu velha!')

#inicio de jogo
jogo()