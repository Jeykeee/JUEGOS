def crearMatrizAlfa(M, N):
    Mat = []
    for i in range(M):
        Mat.append(['']* N)
    return Mat

def leeMatrizAlfa(M):
    for i in range(len(M)):
        for j in range(len(M[0])):
            M[i][j] = input(f"Ingrese MAT[{i}][{j}]: ")
"""
def imprimirMatrizAlfa(M):
    print("_"*31)
    for i in range(len(M)):
        print("_"*31)
        print("|", end = "")
        for j in range(len(M[0])):
            print("_", end = "")
            if M[i][j] =='*':
                print("1", end = "|")
            else:
                print("0", end = "|")
            if j == 9 :
                print("")
                print("_"*31)
        print()
"""
def imprimirMatrizAlfa(matriz):
    filas = len(matriz)
    columnas = len(matriz[0])

    ancho_elemento = max(len(str(elemento)) for fila in matriz for elemento in fila) + 2

    linea_horizontal = "+" + ("-" * ancho_elemento + "+") * columnas
    
    for fila in matriz:
        print(linea_horizontal)
        for elemento in fila:
            print(f"| {str(elemento).center(ancho_elemento - 2)}", end=" ")
        print("|")
    print(linea_horizontal)