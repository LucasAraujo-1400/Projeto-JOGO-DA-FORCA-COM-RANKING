# JOGO DA FORCA COM RANKING
import random

# ---------- DADOS ----------
palavras = ["gato", "casa", "bola", "livro", "ladrao", "canguru", "cachorro",
            "janela", "teclado", "computador", "programar", "biblioteca", "algoritmo"]
ranking = [["Lucas", 50],
           ["Beto", 40],
           ["Leandro", 30]]


# ---------- MENU (procedimento) ----------
def menu():
    print("#################################")
    print("### JOGO DA FORCA COM RANKING ###")
    print("###     1 - Jogar             ###")
    print("###     2 - Ver Ranking       ###")
    print("###     3 - Adicionar palavra ###")
    print("###     4 - Remover palavra   ###")
    print("###     0 - Sair              ###")
    print("#################################")


# ---------- LER OPÇÃO (retorno) ----------
def ler_opcao():
    while True:
        opcao = input("Escolha uma opção: ").strip()
        if opcao in ["0", "1", "2", "3", "4"]:
            return opcao
        print("Opção inválida! Digite de 0 a 4.")


# ---------- LER NOME (retorno) ----------
def ler_nome():
    while True:
        nome = input("Digite seu nome: ").strip()
        if len(nome) >= 2 and nome.isalpha():
            return nome
        print("Nome inválido! Use só letras (mínimo 2).")


# ---------- ESCOLHER NÍVEL (retorno) ----------
def escolher_nivel():
    print("1 - Fácil (até 5 letras)")
    print("2 - Médio (6 a 8 letras)")
    print("3 - Difícil (9 letras ou mais)")
    while True:
        nivel = input("Escolha o nível: ").strip()
        if nivel in ["1", "2", "3"]:
            return nivel
        print("Nível inválido! Digite 1, 2 ou 3.")


# ---------- FILTRAR PALAVRAS (retorno) ----------
def filtrar_palavras(palavras, nivel):
    filtradas = []
    for palavra in palavras:
        tamanho = len(palavra)
        if nivel == "1" and tamanho <= 5:
            filtradas.append(palavra)
        elif nivel == "2" and tamanho >= 6 and tamanho <= 8:
            filtradas.append(palavra)
        elif nivel == "3" and tamanho >= 9:
            filtradas.append(palavra)
    return filtradas


# ---------- ESCOLHER PALAVRA (retorno) ----------
def escolher_palavra(lista):
    posicao = random.randint(0, len(lista) - 1)
    return lista[posicao]


# ---------- MOSTRAR PALAVRA (retorno) ----------
def mostrar_palavra(palavra, tentadas):
    resultado = ""
    for letra in palavra:
        if letra in tentadas:
            resultado = resultado + letra + " "
        else:
            resultado = resultado + "_ "
    return resultado


# ---------- VALIDAR LETRA (retorno True/False) ----------
def validar_letra(letra, tentadas):
    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas UMA letra.")
        return False
    if letra in tentadas:
        print("Você já tentou essa letra.")
        return False
    return True


# ---------- CALCULAR PONTOS (retorno) ----------
def calcular_pontos(erros, nivel):
    base = 100 - erros * 10
    if nivel == "1":
        return base
    elif nivel == "2":
        return base * 2
    else:
        return base * 3


# ---------- DESENHAR FORCA (procedimento) ----------
def desenhar_forca(erros):
    print("  +---+")
    if erros >= 1:
        print("  |   O")
    else:
        print("  |")
    if erros == 2:
        print("  |   |")
    elif erros == 3:
        print("  |  -|")
    elif erros >= 4:
        print("  |  -|-")
    else:
        print("  |")
    if erros == 5:
        print("  |  /")
    elif erros >= 6:
        print("  |  / /")
    else:
        print("  |")
    print("=====")
    print("Erros:", erros, "de 6")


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


# ---------- JOGAR (procedimento) ----------
def jogar(palavras, ranking):
    nome = ler_nome()
    nivel = escolher_nivel()
    lista = filtrar_palavras(palavras, nivel)
    if len(lista) == 0:
        print("Não há palavras nesse nível. Adicione palavras primeiro.")
        return

    palavra = escolher_palavra(lista)
    tentadas = []
    erros = 0

    while erros < 6 and "_" in mostrar_palavra(palavra, tentadas):
        desenhar_forca(erros)
        print(mostrar_palavra(palavra, tentadas))
        print("Letras tentadas:", tentadas)
        letra = input("Digite uma letra: ").strip().lower()
        if validar_letra(letra, tentadas):
            tentadas.append(letra)
            if letra not in palavra:
                erros = erros + 1
                print("Errou!")

    desenhar_forca(erros)
    if "_" not in mostrar_palavra(palavra, tentadas):
        pontos = calcular_pontos(erros, nivel)
        print("Parabéns! A palavra era", palavra, "- você ganhou", pontos, "pontos.")
        atualizar_ranking(ranking, nome, pontos)
    else:
        print("Você perdeu! A palavra era", palavra)
        atualizar_ranking(ranking, nome, 0)


# ---------- ADICIONAR PALAVRA (procedimento) ----------
def adicionar_palavra(palavras):
    nova = input("Nova palavra: ").strip().lower()
    if not nova.isalpha() or len(nova) < 3:
        print("Palavra inválida! Use só letras (mínimo 3).")
    elif nova in palavras:
        print("Essa palavra já existe.")
    else:
        palavras.append(nova)
        print("Palavra adicionada!")


# ---------- REMOVER PALAVRA (procedimento) ----------
def remover_palavra(palavras):
    print("Palavras:", palavras)
    alvo = input("Palavra a remover: ").strip().lower()
    if alvo in palavras and len(palavras) > 1:
        palavras.remove(alvo)
        print("Palavra removida!")
    else:
        print("Não foi possível remover.")


# ---------- PROGRAMA PRINCIPAL ----------
opcao = ""
while opcao != "0":
    menu()
    opcao = ler_opcao()
    if opcao == "1":
        jogar(palavras, ranking)
    elif opcao == "2":
        mostrar_ranking(ranking)
    elif opcao == "3":
        adicionar_palavra(palavras)
    elif opcao == "4":
        remover_palavra(palavras)
print("Até logo!")

