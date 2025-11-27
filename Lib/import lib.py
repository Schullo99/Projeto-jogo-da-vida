import random as r 
from lib import *

altura = 100
largura = 100
px_tamanho = 50

mapa_fundo = get_map(largura,altura, px_tamanho)
e_map  = get_map(altura, largura, px_tamanho)
bg_map = get_map(altura, largura, px_tamanho)

# for i in range(5):
#     for j in range(5):
#          mapa_fundo[i][j] = (255,0,0)
# def quadrado(x1,x2,y1,y2):            
#     for j in range(x1, x2+1):
#         for i in range(y1, y2+1):
#             print(i,j)
#             mapa_fundo[i][j] = (255,0,0)

def quadrado_vazado(x1,x2,y1,y2):            
    for j in range(x1, x2 + 1):
        mapa_fundo[j][y1] = (255,0,0)
        mapa_fundo[j][y2] = (255,0,0)
    for i in range(y1, y2 + 1):
        mapa_fundo[x1][i] = (255,0,0)
        mapa_fundo[x2][i] = (255,0,0)

def contador_vizinhos(y,x,mapa):
    for i in range(x-1, x + 1):
            for j in range(y - 1,y + 1):
                if mapa[i][j]['color'] == (0,0,0):
                    contador_vizinhos += 1
                if mapa[i][j]['color'] == [0][0]:
                    contador_vizinhos -= 1

def ac(e, mapa):
    n = contador_vizinhos(e['y'], e['x'], mapa)
    if n > 3: 
        e['color'] = (255,255,255)


cell = {
        'label' : "BEGIN",
        'func' : ac,
        'z' : 1,
        'color' : (0, 0, 255)
    }




for i in range(largura):
    for j in range(altura):
        





#quadrado(3,5,5,9)
#quadrado_vazado(3,5,5,9)
start(bg_map=mapa_fundo, bg = (255,10, 90),e_map = e_map)