"""
Automação RPA - Desenho de Campo de Futebol 2D no Paint
Script que automatiza a criação de um campo de futebol no Microsoft Paint
"""

import pyautogui
import time
import subprocess
import os

# Configurações do PyAutoGUI
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

def abrir_paint():
    """Abre o Microsoft Paint"""
    print("Abrindo o Paint...")
    try:
        # Abre o Paint via comando do Windows
        subprocess.Popen('mspaint.exe')
        time.sleep(3)  # Aguarda o Paint abrir
        print("Paint aberto com sucesso!")
    except Exception as e:
        print(f"Erro ao abrir o Paint: {e}")
        raise

def maximizar_janela():
    """Maximiza a janela do Paint usando ALT + ESPAÇO + X"""
    print("Maximizando a janela...")
    time.sleep(1)
    pyautogui.hotkey('alt', 'space')
    time.sleep(0.5)
    pyautogui.press('x')
    time.sleep(2)  # Aguarda a janela maximizar
    print("Janela maximizada!")

def encontrar_ferramenta_por_cor(ferramenta_nome, tentativas=5):
    """Seleciona as ferramentas do Paint clicando nas coordenadas"""
    ferramenta_nome = ferramenta_nome.lower()
    time.sleep(0.3)
    
    # Coordenadas das ferramentas que calibrei no meu sistema
    ferramentas_coords = {
        'pincel': (393, 96),
        'retangulo': (516, 86),
        'linha': (451, 86),
        'elipse': (495, 83),
        'preencher': (293, 94),
        'texto': (334, 95)
    }
    
    if ferramenta_nome in ferramentas_coords:
        x, y = ferramentas_coords[ferramenta_nome]
        pyautogui.click(x, y)
        time.sleep(0.8)
        return True
    
    return False

def ativar_area_desenho():
    """Clica no canvas para focar na área de desenho"""
    canvas_x, canvas_y, largura_canvas, altura_canvas = obter_posicao_canvas()
    centro_x = canvas_x + largura_canvas // 2
    centro_y = canvas_y + altura_canvas // 2
    pyautogui.click(centro_x, centro_y)
    time.sleep(0.5)

def obter_posicao_canvas():
    """Retorna a posição e tamanho do canvas do Paint"""
    largura_canvas = 1152
    altura_canvas = 648
    
    # Coordenadas que calibrei no meu monitor
    canvas_x = 385
    canvas_y = 265
    
    return canvas_x, canvas_y, largura_canvas, altura_canvas

def selecionar_cor(r, g, b):
    """Seleciona a cor na paleta do Paint"""
    print(f"Selecionando cor RGB({r}, {g}, {b})...")
    time.sleep(0.3)
    
    # Coordenadas das cores que calibrei
    if r == 34 and g == 139 and b == 34:  # Verde
        pyautogui.click(923, 81)
        time.sleep(0.5)
    elif r == 255 and g == 255 and b == 255:  # Branco
        pyautogui.click(781, 106)
        time.sleep(0.5)
    elif r == 0 and g == 0 and b == 0:  # Preto
        pyautogui.click(780, 82)
        time.sleep(0.5)
    
    time.sleep(0.3)

def desenhar_campo_futebol():
    """Desenha um campo de futebol 2D completo"""
    print("Iniciando desenho do campo de futebol...")
    
    canvas_x, canvas_y, largura_canvas, altura_canvas = obter_posicao_canvas()
    
    # Define as margens e dimensões do campo
    margem_x = 60
    margem_y = 80
    largura_campo = largura_canvas - 2 * margem_x
    altura_campo = altura_canvas - 2 * margem_y
    
    # Calcula as posições do campo
    x1 = canvas_x + margem_x
    y1 = canvas_y + margem_y
    x2 = canvas_x + margem_x + largura_campo
    y2 = canvas_y + margem_y + altura_campo
    
    # Centro do campo
    centro_x = (x1 + x2) // 2
    centro_y = (y1 + y2) // 2
    
    # Desenha o campo verde
    print("Desenhando o campo (retângulo verde)...")
    
    selecionar_cor(34, 139, 34)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('retangulo')
    time.sleep(0.8)
    ativar_area_desenho()
    time.sleep(0.5)
    
    # Desenha o retângulo arrastando do canto superior esquerdo ao inferior direito
    print(f"Desenhando retângulo de ({x1}, {y1}) até ({x2}, {y2})")
    pyautogui.moveTo(x1, y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(x2, y2, duration=2.0)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.5)
    
    # Preenche o campo com verde
    print("Preenchendo o campo com verde...")
    selecionar_cor(34, 139, 34)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('preencher')
    time.sleep(1.0)
    ativar_area_desenho()
    time.sleep(0.5)
    
    centro_retangulo_x = (x1 + x2) // 2
    centro_retangulo_y = (y1 + y2) // 2
    print(f"Preenchendo no ponto ({centro_retangulo_x}, {centro_retangulo_y})")
    pyautogui.moveTo(centro_retangulo_x, centro_retangulo_y)
    time.sleep(0.5)
    pyautogui.click(centro_retangulo_x, centro_retangulo_y)
    time.sleep(2.0)
    
    # Desenha o círculo central
    print("Desenhando círculo central...")
    selecionar_cor(255, 255, 255)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('elipse')
    time.sleep(0.8)
    ativar_area_desenho()
    time.sleep(0.5)
    
    raio_circulo = 110
    circ_x1 = centro_x - raio_circulo
    circ_y1 = centro_y - raio_circulo
    circ_x2 = centro_x + raio_circulo
    circ_y2 = centro_y + raio_circulo
    
    print(f"Desenhando círculo de ({circ_x1}, {circ_y1}) até ({circ_x2}, {circ_y2})")
    pyautogui.moveTo(circ_x1, circ_y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(circ_x2, circ_y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Desenha as áreas de gol
    print("Desenhando áreas de gol...")
    selecionar_cor(255, 255, 255)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('retangulo')
    time.sleep(0.8)
    ativar_area_desenho()
    time.sleep(0.5)
    
    largura_gol = 140
    altura_gol = 280
    
    # Gol esquerdo
    gol_esq_x1 = x1
    gol_esq_y1 = centro_y - altura_gol // 2
    gol_esq_x2 = x1 + largura_gol
    gol_esq_y2 = centro_y + altura_gol // 2
    
    print(f"Desenhando gol esquerdo de ({gol_esq_x1}, {gol_esq_y1}) até ({gol_esq_x2}, {gol_esq_y2})")
    pyautogui.moveTo(gol_esq_x1, gol_esq_y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(gol_esq_x2, gol_esq_y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Gol direito
    gol_dir_x1 = x2 - largura_gol
    gol_dir_y1 = centro_y - altura_gol // 2
    gol_dir_x2 = x2
    gol_dir_y2 = centro_y + altura_gol // 2
    
    print(f"Desenhando gol direito de ({gol_dir_x1}, {gol_dir_y1}) até ({gol_dir_x2}, {gol_dir_y2})")
    pyautogui.moveTo(gol_dir_x1, gol_dir_y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(gol_dir_x2, gol_dir_y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Desenha a linha central vertical em branco
    print("Desenhando linha vertical central...")
    selecionar_cor(255, 255, 255)
    time.sleep(1.0)
    encontrar_ferramenta_por_cor('linha')
    time.sleep(1.0)
    ativar_area_desenho()
    time.sleep(0.5)
    
    print(f"Desenhando linha vertical central de ({centro_x}, {y1}) até ({centro_x}, {y2})")
    pyautogui.moveTo(centro_x, y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(centro_x, y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Clica fora do canvas para desselecionar a linha antes de mudar a cor
    canvas_x, canvas_y, largura_canvas, altura_canvas = obter_posicao_canvas()
    pyautogui.click(canvas_x - 50, canvas_y - 50)
    time.sleep(0.5)
    
    # Desenha as bordas do campo em preto
    print("Desenhando bordas do campo em preto...")
    selecionar_cor(0, 0, 0)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('linha')
    time.sleep(0.8)
    ativar_area_desenho()
    time.sleep(0.5)
    print(f"Desenhando borda superior de ({x1}, {y1}) até ({x2}, {y1})")
    pyautogui.moveTo(x1, y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(x2, y1, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Linha inferior
    print(f"Desenhando borda inferior de ({x1}, {y2}) até ({x2}, {y2})")
    pyautogui.moveTo(x1, y2)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(x2, y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Linha lateral esquerda
    print(f"Desenhando borda esquerda de ({x1}, {y1}) até ({x1}, {y2})")
    pyautogui.moveTo(x1, y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(x1, y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    # Linha lateral direita
    print(f"Desenhando borda direita de ({x2}, {y1}) até ({x2}, {y2})")
    pyautogui.moveTo(x2, y1)
    time.sleep(0.5)
    pyautogui.mouseDown(button='left')
    time.sleep(0.3)
    pyautogui.moveTo(x2, y2, duration=1.5)
    time.sleep(0.3)
    pyautogui.mouseUp(button='left')
    time.sleep(1.0)
    
    print("Campo de futebol desenhado!")

def adicionar_texto():
    """Adiciona o nome completo como assinatura"""
    print(f"Adicionando texto: {NOME_COMPLETO}...")
    time.sleep(0.5)
    
    canvas_x, canvas_y, largura_canvas, altura_canvas = obter_posicao_canvas()
    
    selecionar_cor(0, 0, 0)
    time.sleep(0.8)
    encontrar_ferramenta_por_cor('texto')
    time.sleep(1.0)
    ativar_area_desenho()
    time.sleep(0.5)
    
    pos_x = canvas_x + largura_canvas - 250
    pos_y = canvas_y + altura_canvas - 50
    
    print(f"Clicando na posição ({pos_x}, {pos_y}) para inserir texto...")
    pyautogui.moveTo(pos_x, pos_y)
    time.sleep(0.5)
    pyautogui.click(pos_x, pos_y)
    time.sleep(2.0)
    time.sleep(0.5)
    
    print(f"Digitando: {NOME_COMPLETO}")
    pyautogui.write(NOME_COMPLETO, interval=0.15)
    time.sleep(1.5)
    pyautogui.press('enter')
    time.sleep(1.0)
    pyautogui.click(pos_x - 100, pos_y - 100)
    time.sleep(1.0)
    
    print("Texto adicionado!")

def salvar_arquivo():
    """Salva o arquivo na pasta C:\Atividade1"""
    print("Salvando arquivo...")
    time.sleep(1)
    
    nome_arquivo = NOME_COMPLETO.replace(' ', '_').replace('/', '_').replace('\\', '_')
    caminho_completo = f"C:\\Atividade1\\{nome_arquivo}.png"
    
    # Abre o menu Salvar Como
    try:
        pyautogui.press('f12')
        time.sleep(2)
    except:
        pyautogui.hotkey('alt', 'f')
        time.sleep(0.5)
        pyautogui.press('a')
        time.sleep(2)
    
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.5)
    pyautogui.write(caminho_completo, interval=0.05)
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(2)
    
    # Confirma se aparecer diálogo
    try:
        pyautogui.press('enter')
        time.sleep(1)
    except:
        pass
    
    if os.path.exists(caminho_completo):
        print(f"✓ Arquivo salvo com sucesso em: {caminho_completo}")
    else:
        print(f"⚠ Atenção: Não foi possível verificar se o arquivo foi salvo.")
        print(f"  Caminho esperado: {caminho_completo}")
        print(f"  Verifique manualmente se o arquivo foi salvo.")

def main():
    """Executa toda a automação"""
    print("=" * 50)
    print("INICIANDO AUTOMAÇÃO RPA - CAMPO DE FUTEBOL 2D")
    print("=" * 50)
    
    try:
        abrir_paint()
        maximizar_janela()
        desenhar_campo_futebol()
        adicionar_texto()
        salvar_arquivo()
        
        print("=" * 50)
        print("AUTOMAÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 50)
        
    except Exception as e:
        print(f"Erro durante a execução: {e}")
        raise

if __name__ == "__main__":
   
    NOME_COMPLETO = "Rogelio Claro Fraga"
    
    print("\n" + "=" * 60)
    print("AUTOMAÇÃO RPA - CAMPO DE FUTEBOL 2D NO PAINT")
    print("=" * 60)
    print("\nINSTRUÇÕES IMPORTANTES:")
    print("1. Certifique-se de alterar a variável NOME_COMPLETO acima")
    print("2. Feche outras janelas que possam interferir")
    print("3. Mantenha o mouse nas bordas da tela para ativar o failsafe")
    print("4. O script irá abrir o Paint automaticamente")
    print("\nSe as coordenadas das ferramentas não estiverem corretas,")
    print("use o script 'calibrar_coordenadas.py' para ajustar.")
    print("\n" + "=" * 60)
    print("Pressione Enter para iniciar a automação ou Ctrl+C para cancelar...")
    input()
    
    main()

