#include <iostream>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <cmath>
using namespace std;

// g = costo del nodo, h = heuristica, f = g+h
class Nodo {
public:
    int x, y;
    int g, h, f;

    Nodo(int x=0, int y=0, int g=0, int h=0) {
        this->x = x;
        this->y = y;
        this->g = g;
        this->h = h;
        this->f = g + h;
    }
};

class Mapa {
public:
    int filas, columnas;
    vector<vector<char>> mapa;
    vector<vector<int>> visitado;
    vector<vector<Nodo>> padre;

    Mapa(int filas, int columnas) {
        this->filas = filas;
        this->columnas = columnas;
        mapa.assign(filas, vector<char>(columnas, '.'));
        visitado.assign(filas, vector<int>(columnas, 0));
        padre.assign(filas, vector<Nodo>(columnas, Nodo()));
    }

    // Mapa aleatorio
    void mapaAleatorio() {
        for (int i=0; i<filas; i++) {
            for (int j=0; j<columnas; j++) {
                int r = rand() % 10;
                if (r < 6) mapa[i][j] = '.';
                else if (r < 8) mapa[i][j] = 'A';
                else mapa[i][j] = '#';
            }
        }
    }

    // Mostrar Mapa
    void mostrarMapa() {
        for (int i=0; i<filas; i++) {
            for (int j=0; j<columnas; j++) {
                cout << mapa[i][j];
            }
            cout << endl;
        }
    }

    // Validar dentro del mapa
    bool valido(int x, int y) {
        return (x >= 0 && x < filas && y >= 0 && y < columnas);
    }

    // Costo del terreno
    int terreno(char tipo) {
        if (tipo == '.') return 1;
        else if (tipo == 'A') return 3;
        else if (tipo == '#') return 999;
        else if (tipo == 'E' || tipo == 'S') return 1;
        return 1;
    }
};

// Algoritmo A*
class Astar {
public:
    Mapa &mapa;

    Astar(Mapa &m) : mapa(m) {}

    // Distancia Manhattan
    int heuristica(int x1, int y1, int x2, int y2) {
        return abs(x1 - x2) + abs(y1 - y2);
    }

    void caminocorto(int sx, int sy, int gx, int gy) {
        vector<Nodo> abierta;
        abierta.push_back(Nodo(sx, sy, 0, heuristica(sx, sy, gx, gy)));
        mapa.padre[sx][sy] = Nodo(-1,-1,0,0);

        while (!abierta.empty()) {
            int mejor = 0;
            for (int i=1; i<(int)abierta.size(); i++) {
                if (abierta[i].f < abierta[mejor].f) mejor = i;
            }

            Nodo actual = abierta[mejor];
            abierta.erase(abierta.begin() + mejor);

            if (actual.x == gx && actual.y == gy) {
                cout << "\nCamino encontrado\n";
                return;
            }

            mapa.visitado[actual.x][actual.y] = 1;

            // Recorrer direcciones
            int dx[4] = {-1, 1, 0, 0};
            int dy[4] = {0, 0, -1, 1};

            for (int k=0; k<4; k++) {
                int nuevoX = actual.x + dx[k];
                int nuevoY = actual.y + dy[k];

                if (!mapa.valido(nuevoX, nuevoY) || mapa.mapa[nuevoX][nuevoY] == '#' || mapa.visitado[nuevoX][nuevoY]) 
                    continue;

                int nuevoG = actual.g + mapa.terreno(mapa.mapa[nuevoX][nuevoY]);
                int h = heuristica(nuevoX, nuevoY, gx, gy);
                Nodo vecino(nuevoX, nuevoY, nuevoG, h);

                bool camino_mejor_existe = false;
                for (auto &n : abierta) {
                    if (n.x == nuevoX && n.y == nuevoY && n.g <= nuevoG) {
                        camino_mejor_existe = true;
                        break;
                    }
                }

                if (!camino_mejor_existe) {
                    abierta.push_back(vecino);
                    mapa.padre[nuevoX][nuevoY] = actual;
                }
            }
        }

        cout << "\nCamino no encontrado\n";
    }

    // Marcar el camino correcto
    void marcarCamino(int gx, int gy) {
        Nodo actual = mapa.padre[gx][gy];
        while (actual.x != -1 && actual.y != -1) {
            if (mapa.mapa[actual.x][actual.y] == '.') {
                mapa.mapa[actual.x][actual.y] = '+';
            }
            actual = mapa.padre[actual.x][actual.y];
        }
    }
};

int main() {
    srand(time(0));

    int filas, columnas;
    cout << "Ingresar la cantidad de filas: ";
    cin >> filas;
    cout << "Ingresar la cantidad de columnas: ";
    cin >> columnas;

    Mapa mapa(filas, columnas);
    mapa.mapaAleatorio();

    cout << "Mapa generado" << endl;
    mapa.mostrarMapa();

    int ex, ey, sx, sy;

    // Entrada E
    while (true) {
        cout << "Ingresar las coordenadas de E: ";
        cin >> ex >> ey;
        if (mapa.valido(ex, ey) && mapa.mapa[ex][ey] != '#') break;
    }

    // Entrada S
    while (true) {
        cout << "Ingresar las coordenadas de S: ";
        cin >> sx >> sy;
        if (mapa.valido(sx, sy) && mapa.mapa[sx][sy] != '#' && (ex != sx || ey != sy)) break;
    }

    mapa.mapa[ex][ey] = 'E';
    mapa.mapa[sx][sy] = 'S';

    Astar algoritmo(mapa);

    while (true) {
        for (int i=0; i<filas; i++) {
            for (int j=0; j<columnas; j++) {
                mapa.visitado[i][j] = 0;
                mapa.padre[i][j] = Nodo();
                if (mapa.mapa[i][j] == '+') mapa.mapa[i][j] = '.';
            }
        }

        cout << "Calcular camino" << endl;
        algoritmo.caminocorto(ex, ey, sx, sy);
        algoritmo.marcarCamino(sx, sy);

        cout << "Mapa actualizado" << endl;
        mapa.mostrarMapa();

        char opci;
        cout << "Deseas agregar un nuevo obstaculo (s/n): ";
        cin >> opci;
        if (opci != 's') break;

        while (true) {
            int ox, oy;
            cout << "Coordenadas del nuevo obstaculo: ";
            cin >> ox >> oy;
            if (mapa.valido(ox, oy) && mapa.mapa[ox][oy] != 'E' && mapa.mapa[ox][oy] != 'S') {
                mapa.mapa[ox][oy] = '#';
                break;
            }
        }
    }

    return 0;
}
