import pyglet
from pyglet.window import key
from pyglet.gl import *
from pyglet import shapes

# Criar uma janela
window = pyglet.window.Window(800, 600, "Jogo 3D Simples")

# Definir a taxa de quadros
fps = 60
pyglet.clock.schedule_interval(lambda dt: None, 1.0 / fps)

# Vértices do cubo
vertices = [
    -0.5, -0.5, -0.5,  # v0
    0.5, -0.5, -0.5,   # v1
    0.5, 0.5, -0.5,    # v2
    -0.5, 0.5, -0.5,   # v3
    -0.5, -0.5, 0.5,   # v4
    0.5, -0.5, 0.5,    # v5
    0.5, 0.5, 0.5,     # v6
    -0.5, 0.5, 0.5     # v7
]

# Índices para formar os triângulos que vão compor as faces do cubo
indices = [
    0, 1, 2, 0, 2, 3,   # Face frontal
    4, 5, 6, 4, 6, 7,   # Face traseira
    0, 1, 5, 0, 5, 4,   # Lado esquerdo
    2, 3, 7, 2, 7, 6,   # Lado direito
    0, 3, 7, 0, 7, 4,   # Lado inferior
    1, 2, 6, 1, 6, 5    # Lado superior
]

# Função para configurar a visão 3D
def setup_3d():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, (window.width / window.height), 0.1, 100.0)  # Perspectiva
    glTranslatef(0.0, 0.0, -5)  # Posiciona a câmera
    glMatrixMode(GL_MODELVIEW)
    glEnable(GL_DEPTH_TEST)  # Habilita o teste de profundidade

# Função para
