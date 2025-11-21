"""
Script auxiliar para calibrar as coordenadas das cores na paleta do Paint
Execute este script com o Paint aberto para encontrar as coordenadas corretas das cores
"""

import pyautogui
import time

def mostrar_posicao_cores():
    """Mostra a posição atual do mouse quando você pressionar Enter"""
    print("=" * 50)
    print("CALIBRAÇÃO DE CORES DO PAINT")
    print("=" * 50)
    print("\nInstruções:")
    print("1. Abra o Paint e maximize a janela")
    print("2. Posicione o mouse sobre cada cor na paleta")
    print("3. Pressione Enter para capturar a coordenada")
    print("4. Digite o nome da cor (verde, branco, preto)")
    print("5. Repita para todas as cores necessárias")
    print("6. Digite 'sair' para finalizar\n")
    print("CORES NECESSÁRIAS:")
    print("- verde: para o campo de futebol")
    print("- branco: para as linhas do campo")
    print("- preto: para o texto\n")
    
    coordenadas = {}
    
    while True:
        input("Posicione o mouse sobre a cor e pressione Enter...")
        x, y = pyautogui.position()
        print(f"\nCoordenada capturada: ({x}, {y})")
        
        nome = input("Digite o nome da cor (verde/branco/preto) ou 'sair' para terminar: ")
        
        if nome.lower() == 'sair':
            break
        
        coordenadas[nome.lower()] = (x, y)
        print(f"✓ {nome}: ({x}, {y}) adicionado!\n")
    
    print("\n" + "=" * 50)
    print("COORDENADAS DAS CORES CAPTURADAS:")
    print("=" * 50)
    
    # Mostra as coordenadas no formato do código
    if 'verde' in coordenadas:
        x, y = coordenadas['verde']
        print(f"\n# Verde (campo)")
        print(f"pyautogui.click({x}, {y})")
    
    if 'branco' in coordenadas:
        x, y = coordenadas['branco']
        print(f"\n# Branco (linhas)")
        print(f"pyautogui.click({x}, {y})")
    
    if 'preto' in coordenadas:
        x, y = coordenadas['preto']
        print(f"\n# Preto (texto)")
        print(f"pyautogui.click({x}, {y})")
    
    print("\nCopie essas coordenadas para a função selecionar_cor() no arquivo automacao_paint.py")

if __name__ == "__main__":
    mostrar_posicao_cores()

