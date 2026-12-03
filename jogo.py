# MÓDULO JOGO: regras e partida
from palavras import escolher_nivel, filtrar_palavras, escolher_palavra
from ranking import atualizar_ranking


# ---------- LER NOME (retorno) ----------
def ler_nome():
    while True:
        nome = input("Digite seu nome: ").strip()
        if len(nome) >= 2 and nome.isalpha():
            return nome
        print("Nome inválido! Use só letras (mínimo 2).")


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
