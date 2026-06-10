################################
#     Shimeizi Jin 109947      #
#  Fundamentos de programação  #
#     Projeto 2 2023/2023      #
################################

####################
## TAD intersecao ##
####################

def cria_intersecao(col, row):

    '''
    cria_intersecao: str × int → intersecao
    A função recebe um caracter e um inteiro correspondentes à coluna col e à linha row e devolve a interseção correspondente.
    '''

    if not (type(col) == str and 'A' <= col <= 'S' and len(col) == 1 \
    and type(row) == int and 1 <= row <= 19):
        raise ValueError("cria_intersecao: argumentos invalidos")
    return col, row

def obtem_col(intersect):

    '''
    obtem_col: intersecao → str
    A função recebe uma interseção e devolve a coluna da interseção.
    '''

    col, row = intersect

    if type(intersect) == tuple and len(intersect) == 2 \
    and type(col) == str and 'A' <= col <= 'S' and len(col) == 1 \
    and type(row) == int and 1 <= row <= 19:
        return col
    
def obtem_lin(intersect):

    '''
    obtem_lin(intersect): intersecao → int
    A função recebe uma interseção e devolve a linha da interseção.
    '''

    col, row = intersect

    if type(intersect) == tuple and len(intersect) == 2 \
    and type(col) == str and 'A' <= col <= 'S' and len(col) == 1 \
    and type(row) == int and 1 <= row <= 19:
        return row

def eh_intersecao(intersect):

    '''
    eh_intersecao(intersect): universal → booleano
    A função recebe uma interseção e devolve True caso o seu argumento seja um TAD interseção False caso contrário.
    ''' 

    if isinstance(intersect, tuple) and len(intersect) == 2:
        col, row = obtem_col(intersect), obtem_lin(intersect)
        return type(col) == str and 'A' <= col <= 'S' and len(col) == 1 \
        and type(row) == int and 1 <= row <= 19
    return False

def intersecoes_iguais(intersect_1, intersect_2):

    '''
    intersecoes_iguais(intersect_1, intersect_2): universal × universal → booleano

    A função recebe duas interseções, intersect_1 e intersect_1 e devolve True apenas se 
    as intersect_1, intersect_2 são interseções e são iguais, e False caso contrário.
    '''

    if eh_intersecao(intersect_1) and eh_intersecao(intersect_2):
        return intersect_1 == intersect_2
    return False

def intersecao_para_str(intersect):

    '''
    intersecao_para_str(intersect): intersecao → str
    A função devolve a cadeia de caracteres que representa o seu argumento.
    '''
    if eh_intersecao(intersect):
        col, row = obtem_col(intersect), obtem_lin(intersect)
        return col + str(row)

# Uma função auxiliar que permite terminar se a segunda parte do argumento word é constituido por digito/s
def is_digit(num_str):
    num = ['0','1','2','3','4','5','6','7','8','9']
    for els in num_str:
        if not els in num:
            return False
    return True
    
def str_para_intersecao(word):

    '''
    str_para_intersecao(word): str → intersecao
    A função devolve representada pelo seu argumento.
    '''
            
    col = word[0]
    row = word[1:]
    
    if 2 <= len(word) <= 3 and is_digit(row) \
    and 'A' <= col <= 'S' and len(col) == 1 \
    and 1 <= int(row) <= 19 and 1 <= len(row) <= 2:
        return col, int(row)
    
def obtem_intersecoes_adjacentes(intersect, top_right_inter):
    '''
    obtem_intersecoes_adjacentes(intersect, top_right_inter): intersecao × intersecao → tuplo

    A função devolve um tuplo com as interseções adjacentes à interseção intersect de acordo com a 
    ordem de leitura em que intersect_l corresponde à interseção superior direita do tabuleiro de Go. 
    '''

    adjacents = []
    if eh_intersecao(intersect) and eh_intersecao(top_right_inter):
        let_i, num_i = obtem_col(intersect), obtem_lin(intersect)
        let_l, num_l = obtem_col(top_right_inter), obtem_lin(top_right_inter)

    # Verifique interseção abaixo
    if 1 < num_i <= num_l:
        adjacents.append((let_i, num_i - 1))

    # Verifique interseção à esquerda
    if 'A' < let_i <= let_l:
        adjacents.append((chr(ord(let_i) - 1), num_i))

    # Verifique interseção à direita
    if 'A' <= let_i < let_l:
        adjacents.append((chr(ord(let_i) + 1), num_i))

    # Verifique interseção acima
    if 1 <= num_i < num_l:
        adjacents.append((let_i, num_i + 1))

    return tuple(adjacents) 

def ordena_intersecoes(tup):

    '''
    ordena_intersecoes(tup): tuplo → tuplo

    A função devolve um tuplo de interseções com as mesmas interseções de 
    tup ordenadas de acordo com a ordem de leitura do tabuleiro de Go.
    '''
    
    if eh_intersecao(tup):
        return tup
    
    if (eh_intersecao(intersect) for intersect in tup):
        return tuple(sorted(tup, key=lambda x: (x[1], x[0]))) 

###############
## TAD pedra ##
###############

def cria_pedra_branca():

    '''
    cria_pedra_branca(): {} → pedra
    A função devolve uma pedra pertencente ao jogador branco.
    '''

    return 'O'

def cria_pedra_preta():

    '''
    cria_pedra_preta(): {} → pedra
    A função devolve uma pedra pertencente ao jogador preto.
    '''

    return 'X'

def cria_pedra_neutra():

    '''
    cria_pedra_neutra(): {} → pedra
    A função devolve uma pedra neutra.
    '''

    return '.'

def eh_pedra(stone):

    '''
    eh_pedra(stone): universal → booleano
    A função devolve True caso o seu argumento seja um TAD pedra e False caso contrário.
    '''

    return stone in ('O', 'X', '.')

def eh_pedra_branca(stone):

    '''
    eh_pedra_branca(stone): pedra → booleano
    A função devolve True caso a pedra seja do jogador branco e False caso contrário.
    '''

    return stone == 'O'

def eh_pedra_preta(stone):

    '''
    eh_pedra_preta(stone): pedra → booleano
    A função devolve True caso a pedra seja do jogador preto e False caso contrário.
    '''

    return stone == 'X'

def pedras_iguais(stone_1, stone_2):

    '''
    pedras_iguais(stone_1, stone_2): universal × universal → booleano
    A função devolve True apenas se stone_1 e stone_2 são pedras e são iguais.
    '''

    if eh_pedra(stone_1) and eh_pedra(stone_2):
        return stone_1 == stone_2

def pedra_para_str(stone):

    '''
    pedra_para_str(stone): pedra → str
    A função devolve a cadeia de caracteres que representa o jogador dono da pedra.
    '''

    if eh_pedra(stone):
        return str(stone)

def eh_pedra_jogador(stone):

    '''
    eh_pedra_jogador(stone): pedra → booleano
    A função devolve True caso a pedra seja de um jogador e False caso contrário.
    '''

    if eh_pedra(stone):
        return pedra_para_str(stone) in ('O', 'X')

###############
## TAD goban ##
###############

letters = ' ABCDEFGHIJKLMNOPQRS'

def cria_goban_vazio(size):

    '''
    cria_goban_vazio(size): int → goban
    A função devolve um goban de tamanho size × size, sem interseções ocupadas.
    '''

    # Verificar se o tamanho size é válido, considere um goban pode ser de dimensão 9×9, 13×13 ou 19×19
    if not (isinstance(size, int) and size in (9, 13, 19)):
        raise ValueError('cria_goban_vazio: argumento invalido')
    
    # Criar um goban vazio como uma lista de listas
    goban = [['.' for _ in range(size)] for _ in range(size)]
    return goban

def cria_goban(size, white_stones, black_stones):

    '''
    cria_goban(size, white_stones, black_stones): int × tuplo × tuplo → goban

    A função devolve um goban de tamanho size × size, com as interseções do tuplo white_stones 
    ocupadas por pedras brancas e as interseções do tuplo black_stones por pedras pretas.
    '''

    # Verificar se os argumentos são válidos
    if not (isinstance(size, int) and size in (9, 13, 19) \
        and isinstance(white_stones, tuple) and isinstance(black_stones, tuple)):
        raise ValueError('cria_goban: argumentos invalidos')
    
    # white_stones e black_stones não podem ter interseções comuns
    for els1 in white_stones:
        for els2 in black_stones:
            if els1 == els2:
                raise ValueError('cria_goban: argumentos invalidos')
    
    # white_stones ou black_stones não pode ter interseções duplicadas
    def tem_elementos_repetidos(tuplo):
            unique_els = set()
            for els in tuplo:
                if els in unique_els:
                    return True # Interseções duplicadas
                unique_els.add(els)
            return False # Não tem interseções duplicadas
    
    if tem_elementos_repetidos(white_stones) or tem_elementos_repetidos(black_stones):
        raise ValueError('cria_goban: argumentos invalidos')

    goban = cria_goban_vazio(size)

    # Adicionar as pedras brancas no goban 
    for intersect in white_stones:
        if eh_intersecao(intersect): # Verifique se o tuplo é conjunto de interseções
            col = ord(obtem_col(intersect)) - ord('A')
            row = obtem_lin(intersect) - 1
            if (0 <= col <= size - 1) and (0 <= row <= size - 1):
                goban[col][row] = 'O'
            else:
                raise ValueError('cria_goban: argumentos invalidos')
        else:
            raise ValueError('cria_goban: argumentos invalidos')
            
    # Adicionar as pedras pretas no goban
    for intersect in black_stones:
        if eh_intersecao(intersect):
            col = ord(obtem_col(intersect)) - ord('A')
            row = obtem_lin(intersect) - 1
            if (0 <= col <= size - 1) and (0 <= row <= size - 1):
                goban[col][row] = 'X'
            else:
                raise ValueError('cria_goban: argumentos invalidos')
        else:
            raise ValueError('cria_goban: argumentos invalidos')
            
    return goban

def cria_copia_goban(goban):

    '''
    cria_copia_goban(goban): goban → goban
    A função recebe um goban e devolve uma cópia do goban.
    '''

    return [row[:] for row in goban]

def obtem_ultima_intersecao(goban):

    '''
    obtem_ultima_intersecao(goban): goban → intersecao
    A função devolve a interseção que corresponde ao canto superior direito do goban.
    '''

    size = len(goban)
    return (letters[size], size)

def obtem_pedra(goban, intersect):
    '''
    obtem_pedra(goban, intersect): goban × intersecao → pedra
    A função devolve a pedra na intersecão do goban. Se a posição não estiver ocupada, devolve uma pedra neutra.
    '''

    if eh_intersecao(intersect):
        col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1
    return goban[col][row]

def obtem_cadeia(goban, intersect):

    '''
    obtem_cadeia(goban, intersect): goban × intersecao → tuplo

    A função devolve o tuplo formado pelas interseções das pedras da cadeia que passa pela 
    interseção. Se a posição não estiver ocupada, devolve a cadeia de posições livres.
    '''

    if eh_intersecao(intersect):
        chain = [intersect]

    # Uma função que permite verificar se a interseção adjacente pertence à cadeia
    def verifica_e_adiciona(adjacent, chain):
        if adjacent not in chain and obtem_pedra(goban, adjacent) == obtem_pedra(goban, intersect):
            chain.append(adjacent)

    for current in chain:
        for adjacent in obtem_intersecoes_adjacentes(current, obtem_ultima_intersecao(goban)):
            verifica_e_adiciona(adjacent, chain)
    return ordena_intersecoes(chain)

def coloca_pedra(goban, intersect, stone):

    '''
    coloca_pedra(goban, intersect, stone):goban × intersecao × pedra → goban
    Modifica destrutivamente o goban colocando a pedra do jogador na interseção, e devolve o próprio goban.
    '''

    size = len(goban)
    if eh_intersecao(intersect):
        col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1

    # Verifique se interseção é válida para goban
    if (0 <= col <= size - 1) and (0 <= col <= size - 1):
        goban[col][row] = stone
    return goban

def remove_pedra(goban, intersect):
    
    '''
    remove_pedra(goban, intersect): goban × intersecao → goban
    Modifica destrutivamente o goban removendo a pedra da interseção, e devolve o próprio goban.
    '''

    # Verifique se interseção é ocupada
    if eh_intersecao(intersect):
        col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1
    goban[col][row] = '.'
    return goban

def remove_cadeia(goban, tup):

    '''
    remove_cadeia(goban, tup): goban × tuplo → goban
    Modifica destrutivamente o goban removendo as pedras nas interseções do tuplo, e devolve o próprio goban.
    '''

    if type(tup) == tuple:
        for intersect in tup:
            if eh_intersecao(intersect):
                col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1
                goban[col][row] = '.'
    return goban

def eh_goban(goban):

    '''
    eh_goban(goban):universal → boolean0
    A função devolve True caso o seu argumento seja um TAD goban e False caso contrário.
    '''

    # Verifique se goban é uma lista
    if not isinstance(goban, list):
        return False

    # Verifique se o tamanho de goban é válido
    size = len(goban)
    if type(size) != int and not size in (9, 13, 19):
        return False
    return all(len(row) == size for row in goban)

def eh_intersecao_valida(goban, intersect):

    '''
    eh_intersecao_valida(goban, intersect):goban × intersecao → booleano
    A função devolve True se interseção é válida dentro do goban e False caso contrário .
    '''
    if not eh_goban(goban) or not eh_intersecao(intersect):
        return False
    
    col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1
    size = len(goban)
    return (0 <= col <= size - 1) and (0 <= row <= size - 1)

def gobans_iguais(goban_1, goban_2):

    '''
    gobans_iguais(goban_1, goban_2): universal × universal → booleano
    A função devolve True apenas se goban_1 e goban_2 forem gobans e forem iguais.
    '''

    # Verifique se goban_1 e goban_2 são válidos
    if not (eh_goban(goban_1,) and eh_goban(goban_2)):
            return False
    
    # Verifique se os tamanhos dos gobans são iguais
    if len(goban_1) != len(goban_2) or len(goban_1[0]) != len(goban_2[0]):
        return False

    # Compare cada interseção dos dois gobans
    for i in range(len(goban_1)):
        for j in range(len(goban_1[0])):
            if goban_1[i][j] != goban_2[i][j]:
                return False

    # Se todas as interseções forem iguais, os gobans são iguais
    if goban_1 != goban_2:
        return False
    
    return True

def goban_para_str(goban):

    '''
    goban_para_str(goban):goban_para_str: goban → str
    A função devolve a cadeia de caracteres que representa o goban.
    '''

    if eh_goban(goban):
        size = len(goban)  # O tamanho do goban
    linhas = []

    # Adicione letras das colunas
    linha_de_letras = ['  '] + [chr(ord('A') + col) for col in range(size)]
    linhas.append(' '.join(linha_de_letras))

    for row in range(size - 1, -1, -1):
        linha = [str(row + 1).rjust(2)]

        for col in range(size):
            if goban[col][row] in ['O', 'X', '.']:
                linha.append(goban[col][row])

        linha.append(str(row + 1).rjust(2))
        linhas.append(' '.join(linha))

    # Adicione letras das colunas novamente (igual à primeira linha)
    linhas.append(' '.join(linha_de_letras))
    goban = '\n'.join(linhas)

    return goban

def obtem_territorios(goban):

    '''
    obtem_territorios(goban): goban → tuplo
    A função devolve o tuplo formado pelos tuplos com as interseções de cada território de goban
    '''

    if eh_goban(goban):
        size = len(goban) 

    territories = []  
    visited = [[False] * size for _ in range(size)]

    def busca_territorio(start):
        territory = [] 
        stack = [start]  # Pilha para busca em profundidade

        while stack:
            intersect = stack.pop() 
            if eh_intersecao(intersect):
                col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1 

            # Verifique se a interseção não foi visitada e, a interseção é livre
            if not visited[col][row] and goban[col][row] == '.':
                territory.append(intersect)
                visited[col][row] = True # Marca interseção como visitada

                # Obtem interseções adjacentes e adicione à pilha(stack)
                for adjacent in obtem_intersecoes_adjacentes(intersect, obtem_ultima_intersecao(goban)):
                    if eh_intersecao(adjacent):
                        adj_col = ord(obtem_col(adjacent)) - ord('A')
                        adj_row = obtem_lin(adjacent) - 1

                        if not visited[adj_col][adj_row] and goban[adj_col][adj_row] == '.':
                            stack.append(adjacent)

        return ordena_intersecoes(territory)
    
    for col in range(size):
        for row in range(size):
            intersect = chr(ord('A') + col), row + 1

            if not visited[col][row] and goban[col][row] == '.':
                territory = busca_territorio(intersect)
                territories.append(tuple(territory)) 

    territories_ordenados = sorted(territories, key=lambda territory: (territory[0][1], territory[0][0]))
    return tuple(territories_ordenados)

def obtem_adjacentes_diferentes(goban, tup):

    '''
    obtem_adjacentes_diferentes(goban, tup): goban × tuplo → tuplo

    A função devolve o tuplo ordenado formado pelas interseções adjacentes às interseções do tuplo:
    (a) livres, se as interseções do tuplo estão ocupadas por pedras de jogador
    (b) ocupadas por pedras de jogador, se as interseções do tuplo estão livres
    '''

    adjacents_difs = []
    for intersect in tup:
        if eh_intersecao(intersect):
            col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1 

        for adjacent in obtem_intersecoes_adjacentes(intersect, obtem_ultima_intersecao(goban)):
            if eh_intersecao(adjacent):
                adj_col, adj_row = ord(obtem_col(adjacent)) - ord('A'), obtem_lin(adjacent) - 1
            
            # Se as intersecões do tuplo estão ocupadas por pedras de jogador
            if goban[col][row] == 'O' or goban[col][row] == 'X':
                
                # Verifique se as interseções estão livres
                if goban[adj_col][adj_row] == '.'  and not adjacent in adjacents_difs:
                    adjacents_difs.append(adjacent)

            else:
                # Verifique se as interseções estão ocupadas
                if goban[adj_col][adj_row] == 'X' or goban[adj_col][adj_row] == 'O'  and not adjacent in adjacents_difs:
                    adjacents_difs.append(adjacent)

    return ordena_intersecoes(adjacents_difs)

def jogada(goban, intersect, stone):

    '''
    jogada(goban, intersect, stone): goban × intersecao × pedra → goban

    A função modifica destrutivamente o goban colocando a pedra de jogador na interseção e remove todas as pedras 
    do jogador contrário pertencentes a cadeias adjacentes à interseção sem liberdades, devolvendo o próprio goban
    '''

    # Coloque a pedra na interseção
    goban = coloca_pedra(goban, intersect, stone)
    if eh_intersecao_valida(goban, intersect):
        intersect_chain = obtem_cadeia(goban, intersect)

    chain_list = []
    size = len(goban)

    # Terminar todas as interseções ocupadas do território
    intersects = [] 
    for col in range(size):
        for row in range(size):
            if goban[col][row] == 'X' or goban[col][row] == 'O': # Verifica se interseção é ocupada
                inter = chr(col + 65), row + 1 
                intersects.append(inter) # Conjunto de interseçõess ocupadas

    while intersects != []:
        for inter in intersects:
            chain = obtem_cadeia(goban, inter) 
            for els in chain:
                if els in intersects:
                    intersects.remove(els) 
            if not chain in chain_list: 
                chain_list.append(chain)
    
    # Remover as cadeias que não têm liberdades
    chain_list.remove(intersect_chain)
    for chain in chain_list:
        adjacents = obtem_adjacentes_diferentes(goban, chain)
        if not any(obtem_pedra(goban, adjacent) == '.' for adjacent in adjacents):
                    goban = remove_cadeia(goban, chain)
    return goban

def obtem_pedras_jogadores(goban):

    '''
    obtem_pedras_jogadores(goban): goban → tuplo

    A função devolve um tuplo de dois inteiros que correspondem ao número de 
    interseções ocupadas por pedras do jogador branco e preto, respetivamente
    '''

    size = len(goban)
    white_stone = 0
    black_stone = 0

    for col in range(size):
        for row in range(size):
            intersect = chr(ord('A') + col), row + 1
            stone = obtem_pedra(goban, intersect)

            # Se a interseção fosse ocupada por uma pedra branca
            if stone == 'O':
                white_stone += 1 

            # Se a interseção fosse ocupada por uma pedra preta
            if stone == 'X':
                black_stone += 1 

    return white_stone, black_stone

# 2.2.1

# Função auxiliar que devolve a quem pertence o território
def whose_territory(goban, territory):
    white_adjacents = False
    black_adjacents = False

    for intersect in territory:
        for adjacent in obtem_intersecoes_adjacentes(intersect, obtem_ultima_intersecao(goban)):
            if eh_intersecao(adjacent):
                adj_col, adj_row = ord(obtem_col(adjacent)) - ord('A'), obtem_lin(adjacent) - 1

            if goban[adj_col][adj_row] == 'O':
                white_adjacents = True

            elif goban[adj_col][adj_row] == 'X':
                black_adjacents = True

    # Termina a quem pertence o território
    if white_adjacents and not black_adjacents:
        return 'O'
    elif black_adjacents and not white_adjacents:
        return 'X'
    else:
        return '.'

def calcula_pontos(goban):

    '''
    calcula_pontos(goban): goban → tuple

    Função auxiliar que recebe um goban e devolve o tuplo de dois inteiros 
    com as pontuações dos jogadores branco e preto, respetivamente
    '''

    white_points = 0
    black_points = 0

    # Número de interseções do território de cada um
    for territory in obtem_territorios(goban):
        ownership = whose_territory(goban, territory)
        if ownership == 'O':
            white_points += len(territory)
        elif ownership == 'X':
            black_points += len(territory)

    points = obtem_pedras_jogadores(goban)
    white_points += points[0]
    black_points += points[1]

    return white_points, black_points

# 2.2.2

# Função auxiliar se for um suicidio
def eh_jogada_legal_suicidio(goban, intersect, player):
    if eh_intersecao(intersect):
        col, row = ord(obtem_col(intersect)) - ord('A'), obtem_lin(intersect) - 1 

    goban[col][row] = player
    chains = obtem_cadeia(goban, intersect)

    # Verifica se tem liberdade
    for adjacent in obtem_adjacentes_diferentes(goban, chains):
        if obtem_pedra(goban, adjacent) == '.':
            return True  # não é suicídio

    # Se não há liberdades para a cadeia adversária, então a jogada é um suicídio
    return False

def eh_jogada_legal(goban, intersect, stone, goban_l):

    '''
    eh_jogada_legal(goban, intersect, stone, goban_l): goban × intersecao × pedra × goban → booleano 

    Função auxiliar que recebe um goban, uma interseção, uma pedra de jogador e um outro goban 
    e devolve True se a jogada for legal ou False caso contrário, sem modificar goban ou goban_l. 
    Para a deteção de repetição, considere que goban_l representa o estado de tabuleiro que não 
    pode ser obtido após a resolução completa da jogada.
   '''
    
    # Certifique-se de que a interseção seja válida e vazia no goban atual
    if not (eh_goban(goban) and eh_intersecao(intersect) and eh_pedra(stone) \
        and eh_intersecao_valida(goban, intersect) and obtem_pedra(goban, intersect) == '.'):
        return False

    # Fazer uma cópia temporária do goban para verificar a jogada
    temp_goban = cria_copia_goban(goban)
    temp_goban = jogada(temp_goban, intersect, stone)

    # Verificar se o novo estado temporário é igual ao estado anterior (Ko)
    if gobans_iguais(temp_goban, goban_l):
        return False

    # Verificar se a jogada resulta em suicídio
    if not eh_jogada_legal_suicidio(temp_goban, intersect, stone):
        return False
    return True


# 2.2.3

def turno_jogador(goban, stone, goban_l):

    '''
    turno_jogador(goban, stone, goban_l): goban × pedra × goban → booleano 
    Função auxiliar que recebe um goban, uma pedra de jogador e um outro goban_l, e oferece ao 
    jogador que joga com pedras a opção de passar ou de colocar uma pedra própria numa interseção. 
    Se o jogador passar, função devolve False sem modificar os argumentos. Caso contrário, a função 
    devolve True e modifica destrutivamente o tabuleiro goban de acordo com a jogada realizada.
    '''

    if not(eh_goban(goban) and eh_pedra(stone)):
        return False
    
    while True:
        message = input(f"Escreva uma intersecao ou 'P' para passar [{stone}]:")

        # Se o jogador passou a vez
        if message == 'P':
            return False
        
        # Se o jogador jogou 
        elif eh_intersecao_valida(goban, str_para_intersecao(message)):
            intersect = str_para_intersecao(message)
            if eh_jogada_legal(goban, intersect, stone, goban_l):
                jogada(goban, intersect, stone)
                return True
            
# 2.2.4

def go(size, white_stones, black_stones):

    '''
    go(size, white_stones, black_stones): int × tuple × tuple → booleano

    Função principal que permite jogar um jogo completo do Go de dois jogadores. A função recebe um inteiro correspondente 
    à dimensão do tabuleiro, e dois tuplos (potencialmente vazios) com a representação externa das interseções ocupadas por 
    pedras brancas (white_stones) e pretas (black_stones) inicialmente. O jogo termina quando os dois jogadores passam a vez 
    de jogar consecutivamente. A função devolve True se o jogador com pedras brancas conseguir ganhar o jogo, ou False caso 
    contrário. A função deve verificar a validade dos seus argumentos, gerando um ValueError com a mensagem 'go: argumentos 
    invalidos' caso os seus argumentos não sejam válidos
    '''

    # Verifique se os argumentos são válidos
    if not (isinstance(size, int) and size in (9, 13, 19) \
        and isinstance(white_stones, tuple) and isinstance(black_stones, tuple)):
        raise ValueError('go: argumentos invalidos')
    
    # Verifica se o que está dentro do tuplo é str de interseção
    def verifica_intersecao(tup):
        for word in tup:
            if type(word) != str:
                 raise ValueError('go: argumentos invalidos')
            
            else:
                if 2 <= len(word) <= 3:
                    col = word[0]
                    row = word[1:]
        
                    if not(2 <= len(word) <= 3 and is_digit(row) \
                    and 'A' <= col <= letters[size] and len(col) == 1 \
                    and 1 <= int(row) <= size and 1 <= len(row) <= 2):
                        raise ValueError('go: argumentos invalidos')
            
    verifica_intersecao(white_stones)
    verifica_intersecao(black_stones)

    for els1 in white_stones:
        for els2 in black_stones:
            if els1 == els2:
                raise ValueError('go: argumentos invalidos')
    
    # Se o que está dentro do tuplo é interseção em str então transforma em interseção
    white_inter_list = []
    for inter in white_stones:

        if type(inter) == str:
            i = str_para_intersecao(inter)
            white_inter_list.append(i)
        white_stones = tuple(white_inter_list)

    black_inter_list = []
    for inter in black_stones:
        if type(inter) == str:
            i = str_para_intersecao(inter)
            black_inter_list.append(i)
        black_stones = tuple(black_inter_list)

    goban = cria_goban(size, white_stones, black_stones)

    player = 'X'  # O jogo começa com o jogador de pedras pretas ('X')
    pass_count = 0  # Contador de passagens de vez

    while pass_count < 2:  # O jogo termina quando ambos os jogadores passam a vez
        points = calcula_pontos(goban)
        print(f'Branco (O) tem {points[0]} pontos\nPreto (X) tem {points[1]} pontos')
        print(goban_para_str(goban))

        if turno_jogador(goban, player, goban):
            # O jogador jogou, portanto, resete o contador de passagem
            pass_count = 0
        else:
            # O jogador passou a vez
            pass_count += 1

        player = 'O' if player == 'X' else 'X'  # Alterna entre jogadores
    
    # Exibe o tabuleiro e a pontuação pela última vez
    print(f'Branco (O) tem {points[0]} pontos\nPreto (X) tem {points[1]} pontos')
    print(goban_para_str(goban))

    # Calcula os pontos e determina o resultado
    points = calcula_pontos(goban)
    return points[0] > points[1]