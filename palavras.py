# MÓDULO PALAVRAS: nível, filtro, sorteio, adicionar e remover
import random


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
