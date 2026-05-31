def subconjuntos_soma(nums: list[int], alvo: int) -> list[list[int]]:
    resultado = []
    estados_com_poda = [0]

    def backtrack(inicio: int, atual: list[int], soma_atual: int):
        estados_com_poda[0] += 1

        if soma_atual == alvo:
            resultado.append(list(atual))
            return

        for i in range(inicio, len(nums)):
            # poda: soma parcial já excede o alvo, não vale descer
            if soma_atual + nums[i] > alvo:
                continue

            # escolha
            atual.append(nums[i])

            # desce passando o próximo índice para evitar repetições
            backtrack(i + 1, atual, soma_atual + nums[i])

            # desfaz a escolha
            atual.pop()

    backtrack(0, [], 0)
    return resultado, estados_com_poda[0]


def subconjuntos_soma_sem_poda(nums: list[int], alvo: int) -> int:
    #versão sem poda só para contar estados visitados
    estados = [0]

    def backtrack(inicio: int, atual: list[int], soma_atual: int):
        estados[0] += 1

        if soma_atual == alvo:
            return

        for i in range(inicio, len(nums)):
            # sem poda: desce mesmo se já ultrapassou
            atual.append(nums[i])
            backtrack(i + 1, atual, soma_atual + nums[i])
            atual.pop()

    backtrack(0, [], 0)
    return estados[0]


nums = [1, 2, 3, 4, 5]
alvo = 5

resultado, estados_poda = subconjuntos_soma(nums, alvo)
estados_sem_poda = subconjuntos_soma_sem_poda(nums, alvo)

print(f"entrada: nums={nums}, alvo={alvo}")
print(f"subconjuntos encontrados: {resultado}")
print()
print(f"estados visitados com poda: {estados_poda}")
print(f"estados visitados sem poda: {estados_sem_poda}")
print(f"redução: {estados_sem_poda - estados_poda} estados a menos com poda")