import random


#g= costo del nodo, h= heuristica, f = g+h

class nodo:
    def __init__(self, x=0, y=0, g=0, h=0):
        self.x= x
        self.y= y
        self.g= g
        self.h= h
        self.f= g+h
        
#Distancia Manhattan    
def heuristica(x1,y1,x2,y2):
    return abs (x1 - y1) + abs (x2 - y2)

#Costo del terreno
def terreno(tipo):
    if tipo == '.': 
        return 1 #Es facil pasar
    elif tipo == 'A': 
        return 3 #Es dificil pasar
    elif tipo == '#':
        return 999 #Es imposible pasar
    elif tipo in ['E' , 'S']:
        return 1
    else:
        return 1

#Validacion dentro del mapa
def valido (x, y, filas, columnas):
    return 0 <= x < filas and 0 <= y < columnas

#Algoritmo A*
def caminocorto(sx, sy, gx, gy):
    #Nodos que se deben explorar
    abierta = [nodo(sx, sy, 0, heuristica(sx, sy, gx, gy))]
    padre[sx][sy] = nodo(-1, -1, 0, 0)
    
    #Busca el nodo mas prometedor
    while abierta:
        mejor = 0
        for i in range (1, len(abierta)):
            if abierta[i].f <abierta[mejor].f:
                mejor = i
        
        actual = abierta.pop(mejor)
    
        if (actual.x == gx and actual.y == gy):
            print("\nCamino encontrado\n")
            return
    
        visitado[actual.x][actual.y] = 1
        
        
        #Recorre las dirrecciones
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nuevoX= actual.x + dx
            nuevoY= actual.y + dy   
    
            if not valido(nuevoX, nuevoY, filas, columnas) or mapa[nuevoX][nuevoY] == '#' or visitado[nuevoX][nuevoY]:
                continue
            
            #Calcular los costos
            nuevoG= actual.g + terreno(mapa[nuevoX][nuevoY])
            h= heuristica(nuevoX, nuevoY, gx, gy)
            vecino = nodo(nuevoX, nuevoY, nuevoG, h)

            #Explora todos los nodos de la lista abierta
            camino_mejor_existe= False
            for n in abierta:
                if n.x == nuevoX and n.y == nuevoY and n.g <=nuevoG:
                    break
    
            if not camino_mejor_existe:
                abierta.append(vecino)
                padre[nuevoX][nuevoY] = actual
    
    print("\nCamino no encontrado\n")
    
#Marcar el camino correcto
def marcarCamino(gx,gy):
    actual = padre[gx][gy]
    while actual.x != -1 and actual.y != -1:
        if mapa[actual.x][actual.y] == '.':
            mapa[actual.x][actual.y] = '+'
        actual = padre[actual.x][actual.y]

#Mostrar el mapa
def mostrarMapa():
    for fila in mapa:
        print (''.join(fila))
       
 
filas = int(input("Ingresar la cantidad de filas: "))
columnas= int(input("Ingresar la cantidad de colummnas: "))

mapa = [['.' for _ in range(columnas)] for _ in range (filas)]
visitado = [[0 for _ in range (columnas)] for _ in range (filas)]
padre = [[nodo () for _ in range (columnas)] for _ in range (filas)]

#Mapa aleatorio
for i in range(filas):
    for j in range(columnas):
        r = random.randint(0,9)
        if r < 6:
            mapa[i][j] = '.'
        elif r < 8:
            mapa[i][j] = 'A'
        else:
            mapa[i][j] = '#'
            
print("Mapa generado")
mostrarMapa()

while True:
    ex, ey = map(int, input("Ingresar las coordenadas de E: ").split())
    if (valido(ex, ey, filas, columnas) and mapa[ex][ey] != '#'):
        break

while True:
    sx, sy = map(int, input("Ingresar las coordenadas de S: ").split())
    if(valido(sx, sy, filas, columnas) and mapa[sx][sy] != '#' and (ex != sx or ey !=sy)):
        break
    
mapa[ex][ey] = 'E'
mapa[sx][sy] = 'S'

while True:
    for i in range(filas):
        for j in range(columnas):
            visitado[i][j] = 0
            if mapa[i][j] == '+':
                mapa[i][j] = '.'


    print("Calcular camino")
    caminocorto(ex, ey, sx, sy)
    marcarCamino(sx, sy)
    
    print("Mapa actualizado")
    mostrarMapa()
    
    #Limpia toda la informacion anterior
    opcio = input("Deseas agregar un nuevo pbstaculo? (s/n): ").lower()
    if opcio != 's':
        break
    
    while True:
        ox, oy = map(int, input("Coordenadas del nuevo obstaculos (x ,y): ").split())
        if valido(ox, oy, filas, columnas) and mapa[ox][oy] not in ['E', 'S']:
            mapa[ox][oy] = '#'
            break 

            
        
    

    
        
        
