//Bloque 1
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define filas 15
#define columnas 15

char tablero[filas][columnas];

//Mostrar tablero
void mostrartablero(){
    for(int i = 0; i <filas; i++){
        for(int j = 0; j < columnas; j++){
            printf("%c ", tablero[i][j]);
        }
        printf("\n");
    }
}

//Bloque 3
//Validacion dentro del tablero
int valido(int x, int y){
    return x >= 0 && x < filas && y >= 0 && columnas && (tablero[x][y] == ' ' || tablero[x][y] == 'S');
}

//Resolver el laberinto (backtracking)
int resolver(int x, int y){
    if (tablero[x][y] == 'S') 
        return 1;

    if (tablero[x][y] == ' ')
        tablero[x][y] = '+';
    
    int dx[] ={-1,1,0,0};
    int dy[] ={0,0,-1,1};
    
    for(int i = 0; i < 4; i++){
        int npX = x + dx[i];
        int npY = y + dy[i];
        if (valido(npX,npY)){
            if (resolver(npX,npY))
            return 1; 
        }
    }

    //Camino correcto
    if(tablero[x][y] != 'E')
        tablero[x][y] = '/';
        
    return 0;
}

//Bloque 4
//crear laberinto
void crearlaberinto(){
    for (int i = 0; i < filas; i++){
        for (int j = 0; j < columnas; j++){
            if (i == 0 || j == 0 || i == filas -1 || j == columnas -1)
                tablero[i][j] = '#';
            else {
                if(rand() % 4 == 0)
                    tablero[i][j] = '#';
                else 
                    tablero[i][j] = ' '; 
            }
        }
    }
}

//Imprimir el laberinto
int main(){
    srand(time(NULL));

    crearlaberinto();

    tablero[1][1]= 'E';
    tablero[filas -2][columnas -2] = 'S';

    printf("Laberinto:\n");
    mostrartablero();

    if(resolver(1,1)){
        printf("Camino encontrado\n");
    } else {
        printf("No hay camino\n");
    }

    mostrartablero();
    return 0;

}