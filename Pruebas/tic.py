filas, columna = 10 , 10
tablero = [["[]" for _ in range (columna)] for _ in range(filas)]

gato = [8,5]

tablero[gato[0]][gato[1]] = "🐱"


def mostar_tablero():
    for fila in tablero:
        for celda in fila:
         print(celda, end = "")
        print()
    print()


nueva_fila= gato[0]
nueva_columna= gato[1]

while True:
    mostar_tablero()
    tecla = input("Mover: ")
    
    if tecla == "w":
        nueva_fila = gato[0] -1
        nueva_columna= gato[1] 
        
    mostar_tablero(nueva_fila, nueva_columna)
