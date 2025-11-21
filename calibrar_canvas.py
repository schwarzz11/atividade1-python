"""
Script auxiliar para calibrar a posição do canvas do Paint
Execute este script com o Paint aberto e maximizado
"""

import pyautogui
import time

def calibrar_canvas():
    """Calibra a posição do canvas do Paint"""
    print("=" * 50)
    print("CALIBRAÇÃO DA POSIÇÃO DO CANVAS")
    print("=" * 50)
    print("\nInstruções:")
    print("1. Abra o Paint e maximize a janela")
    print("2. Posicione o mouse no CANTO SUPERIOR ESQUERDO do canvas branco")
    print("3. Pressione Enter para capturar a coordenada")
    print("4. O canvas tem 1152 x 648px (conforme mostrado na barra de status)\n")
    
    input("Posicione o mouse no canto superior esquerdo do canvas e pressione Enter...")
    canvas_x, canvas_y = pyautogui.position()
    
    print(f"\n✓ Canto superior esquerdo do canvas: ({canvas_x}, {canvas_y})")
    print(f"\nAtualize a função obter_posicao_canvas() no arquivo automacao_paint.py:")
    print(f"  canvas_x = {canvas_x}")
    print(f"  canvas_y = {canvas_y}")
    print(f"\nOu use estas coordenadas diretamente no código.")

if __name__ == "__main__":
    calibrar_canvas()

