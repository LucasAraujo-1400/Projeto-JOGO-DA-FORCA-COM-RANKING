# JOGO DA FORCA COM RANKING - programa principal
from palavras import adicionar_palavra, remover_palavra
from ranking import mostrar_ranking
from jogo import jogar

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
