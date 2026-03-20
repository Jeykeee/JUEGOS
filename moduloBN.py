from random import *
import time
import tkinter as tk
from tkinter import scrolledtext
from random import randint

def crearMatriz(M, N):
    Mat = []
    for i in range(M):
        Mat.append(['']* N)
        
    return Mat

def crearYCargarMatriz():
    while True: 
        Tab = crearMatriz(10, 10)
        if cargasBarcos(Tab):
            break
        
    return Tab

def cargasBarcos(TAB):
    barco_linea = [['', '*', ''],
                   ['', '*', ''],
                   ['', '*', '']]
    
    barco_tanque = [['', '*', '*'],
                   ['*', '*', '*'],
                    ['', '*', '*']]

    barco_H = [['*', '*', '*'],
                ['', '*', ''],
               ['*', '*', '*']]

    barco_z = [['*', '*', ''],
               ['', '*', ''],
               ['', '*', '*']]

    rotacion = [0, 90, 180, 270]
    
    # Colocar 1 barco z 
    giro = choice(rotacion)
    rotar_barco(barco_z, giro)
    if not IntentarColocarBarco(TAB, barco_z):
        return False   # Si no se pudo colocar enviar senal
    
    # Colocar 1 barco H
    giro = choice(rotacion)
    rotar_barco(barco_H, giro)
    if not IntentarColocarBarco(TAB, barco_H):
        return False   # Si no se pudo colocar enviar senal
    
    # Colocar 1 barco tanque 
    giro = choice(rotacion)
    rotar_barco(barco_tanque, giro)
    if not IntentarColocarBarco(TAB, barco_tanque):
        return False   # Si no se pudo colocar enviar senal
    
    # Colocar 3 barcos linea
    
    for l in range (3):
        giro = choice(rotacion)
        rotar_barco(barco_linea, giro)
        if not IntentarColocarBarco(TAB, barco_linea):
            return False   # Si no se pudo colocar enviar senal
        
    return True   # Si llego hasta aqui se pudo llenar el tablero 
    
def IntentarColocarBarco(TAB, barco):
    for k in range(500):   #intenta 500 veces 
        x = randint(0, 7)
        y = randint(0, 7)     # Posiciones validas para no desbordar
        if validarPosicion(TAB, x, y) :
            colocar_barco(TAB, barco, x, y)
            return True    # Se pudo colocar
    return False  # No se pudo colocar

def validarPosicion(TAB, x, y):
    for i in range (x - 1 , x + 4):
        for j in range (y - 1, y + 4):
            if (i >= 0 and i <= 9) and (j >= 0 and j <= 9) :
                if TAB[i][j] == '*' :      # si el area ya posee un barco no es valida
                    return False
    return True  # de lo contrario si es posible 

def rotar_barco(barco, giro):
    if giro == 0:
        return 
    elif giro == 90:
        # Hace la transpuesta de la matriz
        for i in range(3): 
            for j in range(3):
                barco[i][j], barco[j][i] = barco[j][i], barco[i][j]
    elif giro == 180:
        # intercambia la columna 0 y 2
        for k in range(3):
            barco[k][0], barco[k][2] = barco[k][0], barco[k][2]
    else :
        # giro de 270 : intercambia las filas luego hace la transpuesta de lo resultate
        for k in range(3):
            barco[k][0], barco[k][2] = barco[k][0], barco[k][2]
        for i in range(3): 
            for j in range(3):
                barco[i][j], barco[j][i] = barco[j][i], barco[i][j]

def colocar_barco(TAB, barco, x, y):
    for i in range(3):
        for j in range (3):
            TAB[i+x][j+y] = barco[i][j]