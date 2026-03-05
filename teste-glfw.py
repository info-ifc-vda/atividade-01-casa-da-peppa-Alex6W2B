import glfw
from OpenGL.GL import *

def init():
    # Define a cor de fundo da janela (Branco)
    glClearColor(1.0, 1.0, 1.0, 1.0)

def desenhar_teto():
    # Usamos triângulos para o teto
    glBegin(GL_TRIANGLES)
    glColor3f(0.8, 0.2, 0.2)  # Vermelho
    glVertex2f(0.0, 0.6)      # Topo
    glVertex2f(-0.6, 0.1)     # Canto inferior esquerdo
    glVertex2f(0.6, 0.1)      # Canto inferior direito
    glEnd()

def desenhar_paredes():
    # Usamos Quads (quadriláteros) para a base da casa
    glBegin(GL_QUADS)
    glColor3f(0.2, 0.5, 0.8)  # Azul
    glVertex2f(-0.5, 0.1)     # Canto superior esquerdo
    glVertex2f(0.5, 0.1)      # Canto superior direito
    glVertex2f(0.5, -0.6)     # Canto inferior direito
    glVertex2f(-0.5, -0.6)    # Canto inferior esquerdo
    glEnd()

def desenhar_porta():
    # Outro Quad para a porta
    glBegin(GL_QUADS)
    glColor3f(0.4, 0.2, 0.1)  # Marrom
    glVertex2f(-0.15, -0.2)   # Canto superior esquerdo
    glVertex2f(0.15, -0.2)    # Canto superior direito
    glVertex2f(0.15, -0.6)    # Canto inferior direito
    glVertex2f(-0.15, -0.6)   # Canto inferior esquerdo
    glEnd()

def render():
    # Limpa o buffer de cor antes de desenhar o próximo frame
    glClear(GL_COLOR_BUFFER_BIT)
    
    # A ordem de chamada importa: o que é desenhado por último fica por cima
    desenhar_paredes()
    desenhar_porta()
    desenhar_teto()

def main():
    if not glfw.init(): # Inicializa a biblioteca glfw com verificação de segurança
        return
        
    window = glfw.create_window(800, 600, "Minha Casa em OpenGL", None, None)
    if not window:
        glfw.terminate()
        return
        
    glfw.make_context_current(window) # Cria o contexto

    init()

    while not glfw.window_should_close(window): # Roda enquanto não fecha a janela
        glfw.poll_events() # CORRIGIDO: Adicionado os () que faltavam no original
        render()
        glfw.swap_buffers(window)
        
    glfw.terminate()

if __name__ == "__main__":
    main()

# Executar em bash
# pip install virtualenv
# virtualenv .env
# source .env/Scripts/activate
# pip install glfw
# pip install pyopengl
# python teste-glfw.py