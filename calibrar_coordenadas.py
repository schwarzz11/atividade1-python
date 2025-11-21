"""
Script auxiliar para calibrar as coordenadas das ferramentas do Paint
Execute este script com o Paint aberto para encontrar as coordenadas corretas
"""

import pyautogui
import time

def mostrar_posicao_mouse():
    """Mostra a posição atual do mouse quando você pressionar Enter"""
    print("=" * 50)
    print("CALIBRAÇÃO DE COORDENADAS DO PAINT")
    print("=" * 50)
    print("\nInstruções:")
    print("1. Abra o Paint e maximize a janela")
    print("2. Posicione o mouse sobre cada ferramenta/área")
    print("3. Pressione Enter para capturar a coordenada")
    print("4. Digite o nome da ferramenta/área")
    print("5. Repita para todas as ferramentas necessárias")
    print("6. Digite 'sair' para finalizar\n")
    
    coordenadas = {}
    
    while True:
        input("Posicione o mouse e pressione Enter...")
        x, y = pyautogui.position()
        print(f"\nCoordenada capturada: ({x}, {y})")
        
        nome = input("Digite o nome desta ferramenta/área (ou 'sair' para terminar): ")
        
        if nome.lower() == 'sair':
            break
        
        coordenadas[nome] = (x, y)
        print(f"✓ {nome}: ({x}, {y}) adicionado!\n")
    
    print("\n" + "=" * 50)
    print("COORDENADAS CAPTURADAS:")
    print("=" * 50)
    for nome, (x, y) in coordenadas.items():
        print(f"'{nome}': ({x}, {y}),")
    
    print("\nCopie essas coordenadas para o arquivo automacao_paint.py")

if __name__ == "__main__":
    mostrar_posicao_mouse()

