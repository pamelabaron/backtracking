def n_rainhas(n: int) -> list[list[int]]:
    solucoes = []

    # conjuntos para verificar conflitos em o(1)
    colunas_usadas = set()
    diag_principal = set()   # linha - coluna é constante na diagonal principal
    diag_secundaria = set()  # linha + coluna é constante na diagonal secundária

    def backtrack(linha: int, posicoes: list[int]):
        # caso base: coloca rainhas em todas as linhas
        if linha == n:
            solucoes.append(list(posicoes))
            return

        for col in range(n):
            # poda: verifica conflito de coluna e diagonais
            if col in colunas_usadas:
                continue
            if (linha - col) in diag_principal:
                continue
            if (linha + col) in diag_secundaria:
                continue

            # escolha
            posicoes.append(col)
            colunas_usadas.add(col)
            diag_principal.add(linha - col)
            diag_secundaria.add(linha + col)

            # desce para a próxima linha
            backtrack(linha + 1, posicoes)

            # desfaz a escolha
            posicoes.pop()
            colunas_usadas.remove(col)
            diag_principal.remove(linha - col)
            diag_secundaria.remove(linha + col)

    backtrack(0, [])
    return solucoes


def imprimir_solucao(solucao: list[int], numero: int):
    n = len(solucao)
    print(f"solução {numero}: {solucao}")
    for linha in range(n):
        linha_str = ""
        for col in range(n):
            if solucao[linha] == col:
                linha_str += "Q "
            else:
                linha_str += ". "
        print(linha_str.strip())
    print()


# tabuleiro 4×4
n = 4
solucoes = n_rainhas(n)
print(f"=== n-rainhas para n={n} ===")
print(f"total de soluções: {len(solucoes)}  (esperado: 2)")
print()
for i, sol in enumerate(solucoes, 1):
    imprimir_solucao(sol, i)

# bônus
n = 8
solucoes_8 = n_rainhas(n)
print(f"bônus: n-rainhas para n={n}")
print(f"total de soluções: {len(solucoes_8)} (esperado: 92)")