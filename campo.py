import random
import os
import time

TAMANHO = 5
MINAS = 2
ARQUIVO_RANKING = "ranking.txt"

pontos = 0
tabuleiro = []
visivel = []

def criar_tabuleiro():
    for i in range(TAMANHO):
        tabuleiro.append([])
        visivel.append([])
        for j in range(TAMANHO):
            tabuleiro[i].append(0)
            visivel[i].append("🟥")

def colocar_minas():
    minas_colocadas = 0
    while minas_colocadas < MINAS:
        x = random.randint(0, TAMANHO - 1)
        y = random.randint(0, TAMANHO - 1)
        if tabuleiro[x][y] != "💣":
            tabuleiro[x][y] = "💣"
            minas_colocadas += 1

def contar_minas_vizinhas(x, y):
    contador = 0
    for i in range(x - 1, x + 2):
        for j in range(y - 1, y + 2):
            if 0 <= i < TAMANHO and 0 <= j < TAMANHO:
                if tabuleiro[i][j] == "💣":
                    contador += 1
    return contador

def mostrar_tabuleiro():
    os.system("cls" if os.name == "nt" else "clear")
    print("\n    ", end="")
    for i in range(TAMANHO):
        print(i + 1, end="   ")
    print("\n")
    for i in range(TAMANHO):
        print(i + 1, end="  ")
        for j in range(TAMANHO):
            print(visivel[i][j], end="  ")
        print("\n")

def escolher_posicao():
    while True:
        pos = input("Escolha posição (linha,coluna): ")
        if len(pos) != 2:
            print("Digite dois números. Ex: 23")
            continue
        x = int(pos[0]) - 1
        y = int(pos[1]) - 1
        if x < 0 or x >= TAMANHO or y < 0 or y >= TAMANHO:
            print("Posição inválida")
            continue
        if visivel[x][y] != "🟥":
            print("Você já abriu essa posição")
            continue
        return x, y

def verificar_vitoria():
    for i in range(TAMANHO):
        for j in range(TAMANHO):
            if visivel[i][j] == "🟥" and tabuleiro[i][j] != "💣":
                return False
    return True

def salvar_pontuacao(nome, pontos):
    with open(ARQUIVO_RANKING, "a", encoding="utf-8") as f:
        f.write(f"{nome},{pontos}\n")
    print("\n✅ Pontuação salva com sucesso!")


def mostrar_ranking():
    if not os.path.exists(ARQUIVO_RANKING):
        print("\nNenhuma pontuação registrada ainda.")
        return

    jogadores = []
    with open(ARQUIVO_RANKING, "r", encoding="utf-8") as f:
        for linha in f:
            partes = linha.strip().split(",")
            if len(partes) == 2:
                try:
                    jogadores.append((partes[0], int(partes[1])))
                except ValueError:
                    continue

    if not jogadores:
        print("\nNenhuma pontuação registrada ainda.")
        return

    jogadores.sort(key=lambda x: x[1], reverse=True)

    print("\n🏆 RANKING DOS JOGADORES:")
    print("=" * 35)
    for i, (n, p) in enumerate(jogadores, 1):
        print(f"  {i}. {n} — {p} pontos")
    print("=" * 35)

def jogo():
    global pontos
    while True:
        mostrar_tabuleiro()
        print("Pontos:", pontos)
        x, y = escolher_posicao()

        if tabuleiro[x][y] == "💣":
            visivel[x][y] = "💣"
            mostrar_tabuleiro()
            print("\n💥 BOOM! Você encontrou uma bomba!")
            print("Fim de jogo!")
            break

        minas = contar_minas_vizinhas(x, y)
        if minas == 0:
            visivel[x][y] = "🟩"
        else:
            visivel[x][y] = "🟦"

        pontos += 10

        if verificar_vitoria():
            mostrar_tabuleiro()
            print("\n🎉 PARABÉNS! Você limpou todo o campo!")
            break

        print("\n✅ Área segura!")
        time.sleep(1)

criar_tabuleiro()
colocar_minas()

print("=================================")
print("        💣 CAMPO MINADO 💣")
print("=================================")
print("Existem 2 bombas escondidas no campo...")
print("🟥 = Não revelado  |  🟩 = Seguro  |  🟦 = Tem minas vizinhas\n")

nome = input("Digite seu nome: ")

jogo()

print("\n============================")
print("Jogador:", nome)
print("Pontuação final:", pontos)
print("============================")

salvar_pontuacao(nome, pontos)

ver = input("\nDeseja ver o ranking? (s/n): ")
if ver.lower() == "s":
    mostrar_ranking()

input("\nPressione Enter para sair...")