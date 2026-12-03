# MÓDULO RANKING: matriz [nome, pontos]


# ---------- ORDENAR RANKING (procedimento) ----------
def ordenar_ranking(ranking):
    for i in range(len(ranking)):
        for j in range(len(ranking) - 1 - i):
            if ranking[j][1] < ranking[j + 1][1]:
                aux = ranking[j]
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = aux


# ---------- ATUALIZAR RANKING (procedimento) ----------
def atualizar_ranking(ranking, nome, pontos):
    encontrou = False
    for linha in ranking:
        if linha[0].lower() == nome.lower():
            linha[1] = linha[1] + pontos
            encontrou = True
    if not encontrou:
        ranking.append([nome, pontos])
    ordenar_ranking(ranking)


# ---------- MOSTRAR RANKING (procedimento, laço duplo) ----------
def mostrar_ranking(ranking):
    print("=== RANKING ===")
    for i in range(len(ranking)):
        for j in range(2):
            print(ranking[i][j], end="   ")
        print()
    print()
