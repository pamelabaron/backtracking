chamadas = [0]


def encontrar_vazia(tab: list[list[int]]):
    # retorna (linha, coluna) da primeira célula vazia, ou none
    for i in range(len(tab)):
        for j in range(len(tab[0])):
            if tab[i][j] == 0:
                return (i, j)
    return None


def valido(tab: list[list[int]], linha: int, col: int, num: int) -> bool:
    # verifica se num pode ser colocado em (linha, col)
    n = len(tab)

    # checa a linha
    if num in tab[linha]:
        return False

    # checa a coluna
    for i in range(n):
        if tab[i][col] == num:
            return False

    # checa o bloco 2×2
    tamanho_bloco = 2
    bloco_linha = (linha // tamanho_bloco) * tamanho_bloco
    bloco_col = (col // tamanho_bloco) * tamanho_bloco

    for i in range(bloco_linha, bloco_linha + tamanho_bloco):
        for j in range(bloco_col, bloco_col + tamanho_bloco):
            if tab[i][j] == num:
                return False

    return True


def resolver_sudoku(tabuleiro: list[list[int]]) -> bool:
    #modifica o tabuleiro in-place. retorna true se há solução
    chamadas[0] += 1

    celula = encontrar_vazia(tabuleiro)

    # caso base: não há células vazias, o sudoku está resolvido
    if celula is None:
        return True

    linha, col = celula
    n = len(tabuleiro)

    for num in range(1, n + 1):
        # poda: só tenta números que não causam conflito
        if valido(tabuleiro, linha, col, num):
            # escolha
            tabuleiro[linha][col] = num

            # desce na recursão
            if resolver_sudoku(tabuleiro):
                return True

            # desfaz a escolha 
            tabuleiro[linha][col] = 0

    return False


#bônus: heurística mrv 

chamadas_mrv = [0]


def candidatos(tab: list[list[int]], linha: int, col: int) -> list[int]:
    #retorna os números válidos para a célula (linha, col)
    n = len(tab)
    return [num for num in range(1, n + 1) if valido(tab, linha, col, num)]


def encontrar_vazia_mrv(tab: list[list[int]]):
    #retorna a célula vazia com menos candidatos possíveis (mrv)
    melhor = None
    menos_candidatos = float("inf")

    for i in range(len(tab)):
        for j in range(len(tab[0])):
            if tab[i][j] == 0:
                qtd = len(candidatos(tab, i, j))
                if qtd < menos_candidatos:
                    menos_candidatos = qtd
                    melhor = (i, j)

    return melhor


def resolver_sudoku_mrv(tabuleiro: list[list[int]]) -> bool:
    #versão com heurística mrv
    chamadas_mrv[0] += 1

    celula = encontrar_vazia_mrv(tabuleiro)

    if celula is None:
        return True

    linha, col = celula

    for num in candidatos(tabuleiro, linha, col):
        tabuleiro[linha][col] = num

        if resolver_sudoku_mrv(tabuleiro):
            return True

        tabuleiro[linha][col] = 0

    return False


def imprimir_tabuleiro(tab: list[list[int]]):
    for linha in tab:
        print(linha)


tabuleiro = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [2, 0, 0, 3],
    [4, 0, 0, 1],
]

# resolve com backtracking simples
chamadas[0] = 0
resolvido = resolver_sudoku(tabuleiro)

print("=== backtracking simples ===")
if resolvido:
    print("solução encontrada:")
    imprimir_tabuleiro(tabuleiro)
else:
    print("sem solução.")
print(f"chamadas recursivas: {chamadas[0]}")

# bônus: resolve com mrv
tabuleiro_mrv = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [2, 0, 0, 3],
    [4, 0, 0, 1],
]
chamadas_mrv[0] = 0
resolvido_mrv = resolver_sudoku_mrv(tabuleiro_mrv)

print()
print(" bônus: backtracking com heurística mrv")
if resolvido_mrv:
    print("solução encontrada:")
    imprimir_tabuleiro(tabuleiro_mrv)
else:
    print("sem solução.")
print(f"chamadas recursivas com mrv: {chamadas_mrv[0]}")
print()
print(f"redução com mrv: {chamadas[0] - chamadas_mrv[0]} chamadas a menos")