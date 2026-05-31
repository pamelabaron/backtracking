def permutacoes(s: str) -> list[str]:
    resultado = []

    def backtrack(atual: list[str], usados: set[int]):
        # caso base: monta uma permutação completa
        if len(atual) == len(s):
            resultado.append("".join(atual))
            return

        for i in range(len(s)):
            # poda: pula caracteres já usados neste caminho
            if i in usados:
                continue

            # escolha
            atual.append(s[i])
            usados.add(i)

            # desce na recursão
            backtrack(atual, usados)

            # desfaz a escolha
            atual.pop()
            usados.remove(i)

    backtrack([], set())
    return resultado


entrada = "ABC"
saida = permutacoes(entrada)

print(f"entrada: {repr(entrada)}")
print(f"total de permutações: {len(saida)}  (esperado: {len(entrada)}! = 6)")
print(f"saída: {saida}")

# teste
print()
entrada2 = "AB"
saida2 = permutacoes(entrada2)
print(f"entrada: {repr(entrada2)}")
print(f"saída: {saida2}")