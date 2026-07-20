import os
import time
import random

FILAS = 20
COLUMNAS = 40
VIVA = 1
MUERTA = 0


def crear_tablero_vacio(filas, columnas):
    return [[MUERTA for _ in range(columnas)] for _ in range(filas)]


def crear_tablero_aleatorio(filas, columnas, probabilidad_vida=0.3):
    tablero = crear_tablero_vacio(filas, columnas)
    for i in range(filas):
        for j in range(columnas):
            if random.random() < probabilidad_vida:
                tablero[i][j] = VIVA
    return tablero


def contar_vecinos_vivos(tablero, fila, columna):
    filas = len(tablero)
    columnas = len(tablero[0])
    vivos = 0

    for delta_fila in (-1, 0, 1):
        for delta_columna in (-1, 0, 1):
            if delta_fila == 0 and delta_columna == 0:
                continue  # esa es la propia celda, no un vecino

            fila_vecino = (fila + delta_fila) % filas
            columna_vecino = (columna + delta_columna) % columnas
            vivos += tablero[fila_vecino][columna_vecino]

    return vivos


def siguiente_generacion(tablero):
    filas = len(tablero)
    columnas = len(tablero[0])
    nuevo_tablero = crear_tablero_vacio(filas, columnas)

    for i in range(filas):
        for j in range(columnas):
            vecinos_vivos = contar_vecinos_vivos(tablero, i, j)
            celda_actual = tablero[i][j]

            if celda_actual == VIVA:
                if vecinos_vivos in (2, 3):
                    nuevo_tablero[i][j] = VIVA
                else:
                    nuevo_tablero[i][j] = MUERTA
            else:
                if vecinos_vivos == 3:
                    nuevo_tablero[i][j] = VIVA
                else:
                    nuevo_tablero[i][j] = MUERTA

    return nuevo_tablero


def imprimir_tablero(tablero, generacion):
    os.system("cls" if os.name == "nt" else "clear")
    print(f"Generación: {generacion}\n")
    for fila in tablero:
        linea = "".join("■ " if celda == VIVA else ". " for celda in fila)
        print(linea)


def colocar_planeador(tablero, fila_inicio, columna_inicio):
    forma = [
        (0, 1),
        (1, 2),
        (2, 0), (2, 1), (2, 2),
    ]
    for delta_fila, delta_columna in forma:
        tablero[fila_inicio + delta_fila][columna_inicio + delta_columna] = VIVA


def main():
    tablero = crear_tablero_vacio(FILAS, COLUMNAS)
    colocar_planeador(tablero, 1, 1)
    generacion = 0
    try:
        while True:
            imprimir_tablero(tablero, generacion)
            tablero = siguiente_generacion(tablero)
            generacion += 1
            time.sleep(0.2) 
    except KeyboardInterrupt:
        print("\nSimulación detenida.")


if __name__ == "__main__":
    main()