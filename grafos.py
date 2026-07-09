import random
import os

ordem = 0
matriz = []

def menu():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\n======   MENU DE CONTROLE    ======")
    print("= 1: Inicializar a Matriz         =")
    print("= 2: Imprimir a Matriz            =")
    print("= 3: Inserir valor na Matriz      =")
    print("= 4: Inserir valor na Matriz auto =")
    print("= 5: Percorrer a Matriz           =")
    print("= 6: Matriz Padrão                =")
    print("= 7: Algoritmo de Floyd           =")
    print("= 8: Algoritmo de Bellman-Ford    =")
    print("= 9: Algoritmo de Dijkstra        =")
    print("= 10: Sair do Programa            =")
    print("===================================")
    try:
        resposta = int(input("Digite a opcao do menu: "))
        return resposta
    except ValueError:
        return -1

def limpar_matriz():
    global matriz
    matriz = [[float('inf')] * ordem for _ in range(ordem)]

def imprimir_matriz():
    print()
    for l in range(ordem):
        for c in range(ordem):
            if matriz[l][c] == float('inf'):
                print("INF ", end="")
            else:
                print(f"{int(matriz[l][c]):3} ", end="")
        print()
    input("\nPressione Enter para prosseguir...")

def gravar_valor(a, b, c):
    if 0 <= a < ordem and 0 <= b < ordem:
        matriz[a][b] = c
        print(f"\nO valor {c} foi gravado na posicao[{a},{b}] da Matriz")
    else:
        print("\n Posição inválida")
    input("Pressione Enter para prosseguir...")

def gravar_valor_auto():
    for l in range(ordem):
        for c in range(ordem):
            if l == c:
                matriz[l][c] = 0 
            else:
                matriz[l][c] = random.randint(0, 19)  
    print("\n Matriz preenchida por completo de forma aleatória")
    input("Pressione Enter para prosseguir...")

def percorrer(origem, destino, total, caminho, passo):
    if len(caminho) <= passo:
        caminho.append(origem)
    else:
        caminho[passo] =起源
    passo += 1

    if origem == destino:
        print(f"\n Caminho encontrado com sucesso. Peso total: {total}")
        print(" -> ".join(str(caminho[i] + 1) for i in range(passo)))
        return

    for c in range(ordem):
        if matriz[origem][c] > 0 and matriz[origem][c] != float('inf'):
            peso_aresta = matriz[origem][c]
            percorrer(c, destino, total + peso_aresta, caminho, passo)

def floyd():
    distancia = [[matriz[i][j] for j in range(ordem)] for i in range(ordem)]

    for k in range(ordem):
        for i in range(ordem):
            for j in range(ordem):
                if (distancia[i][k] != float('inf') and 
                    distancia[k][j] != float('inf') and 
                    distancia[i][k] + distancia[k][j] < distancia[i][j]):
                    distancia[i][j] = distancia[i][k] + distancia[k][j]

    for i in range(ordem):
        if distancia[i][i] < 0:
            print("O grafo contém um ciclo negativo. O algoritmo de Floyd não pode ser aplicado.")
            return

    print("Matriz de distância após o algoritmo de Floyd:")
    print("   " + "".join(f"{c + 1}\t" for c in range(ordem)))
    
    for i in range(ordem):
        print(f"{i + 1}  ", end="")
        for j in range(ordem):
            if distancia[i][j] == float('inf'):
                print("INF\t", end="")
            else:
                print(f"{int(distancia[i][j])}\t", end="")
        print()
    input("\n Pressione enter para prosseguir...")

def bellman_ford(origem):
    distancia = [float('inf')] * ordem
    predecessor = [-1] * ordem
    
    distancia[origem - 1] = 0

    for _ in range(ordem - 1):
        for i in range(ordem):
            for j in range(ordem):
                if (matriz[i][j] != float('inf') and 
                    distancia[i] != float('inf') and 
                    distancia[i] + matriz[i][j] < distancia[j]):
                    distancia[j] = distancia[i] + matriz[i][j]
                    predecessor[j] = i

    for i in range(ordem):
        for j in range(ordem):
            if (matriz[i][j] != float('inf') and 
                distancia[i] != float('inf') and 
                distancia[i] + matriz[i][j] < distancia[j]):
                print("Ciclo negativo detectado.")
                return

    print("Vértice  Distância da origem  Caminho")
    for i in range(ordem):
        dist_str = "INF" if distancia[i] == float('inf') else str(int(distancia[i]))
        print(f"{i + 1}\t\t{dist_str}\t\t\t", end="")
        atual = i
        caminho_bf = [str(atual + 1)]
        while predecessor[atual] != -1:
            caminho_bf.append(str(predecessor[atual] + 1))
            atual = predecessor[atual]
        print(" <- ".join(caminho_bf))
    input("\n Pressione Enter para prosseguir...")

def dijkstra(origem):
    distancia = [float('inf')] * ordem
    visitado = [False] * ordem

    distancia[origem - 1] = 0

    for _ in range(ordem - 1):
        u = -1
        min_distancia = float('inf')
        for v in range(ordem):
            if not visitado[v] and distancia[v] <= min_distancia:
                min_distancia = distancia[v]
                u = v

        if u == -1 or distancia[u] == float('inf'):
            break
            
        visitado[u] = True

        for v in range(ordem):
            if (not visitado[v] and 
                matriz[u][v] != float('inf') and 
                distancia[u] + matriz[u][v] < distancia[v]):
                distancia[v] = distancia[u] + matriz[u][v]

    print("Vértice   Distância da origem")
    for i in range(ordem):
        dist_str = "INF" if distancia[i] == float('inf') else str(int(distancia[i]))
        print(f"{i + 1}\t\t{dist_str}")
    input("\n Pressione enter para prosseguir...")

def main():
    global ordem
    try:
        ordem = int(input("\n Informe a ordem da Matriz: "))
        while ordem > 100 or ordem <= 0:
            ordem = int(input("\n Informe a ordem da Matriz (1 a 100): "))
    except ValueError:
        print("Ordem inválida. Encerrando.")
        return

    limpar_matriz()

    while True:
        resposta = menu()
        if resposta == 1:
            limpar_matriz()
        elif resposta == 2:
            imprimir_matriz()
        elif resposta == 3:
            try:
                lin = int(input("\n Informe a linha: "))
                col = int(input("\n Informe a coluna: "))
                vlr = int(input("\n Informe o valor: "))
                gravar_valor(lin, col, vlr)
            except ValueError:
                print("Valores inválidos.")
        elif resposta == 4:
            gravar_valor_auto()
        elif resposta == 5:
            try:
                origem = int(input("\n Informe a origem: "))
                destino = int(input("\n Informe o destino: "))
                percorrer(origem - 1, destino - 1, 0, [], 0)
                input("\n Pressione Enter para prosseguir...")
            except ValueError:
                print("Entradas inválidas.")
        elif resposta == 6:
            limpar_matriz()
            config_padrao = [(0, 1, 10), (0, 3, 30), (0, 4, 100), (1, 2, 50), (2, 4, 10), (3, 2, 20), (3, 4, 60)]
            for l, c, v in config_padrao:
                if l < ordem and c < ordem:
                    matriz[l][c] = v
        elif resposta == 7:
            floyd()
        elif resposta == 8:
            try:
                origem = int(input("\n Informe a origem: "))
                if 1 <= origem <= ordem:
                    bellman_ford(origem)
                else:
                    print("Origem fora dos limites.")
            except ValueError:
                print("Entrada inválida.")
        elif resposta == 9:
            try:
                origem = int(input("\n Informe a origem: "))
                if 1 <= origem <= ordem:
                    dijkstra(origem)
                else:
                    print("Origem fora dos limites.")
            except ValueError:
                print("Entrada inválida.")
        elif resposta == 10:
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")
            input("Pressione Enter para prosseguir...")

if __name__ == "__main__":
    main()