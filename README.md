# Automação RPA - Campo de Futebol 2D no Paint

Este projeto implementa uma automação RPA (Robotic Process Automation) que cria automaticamente um desenho de campo de futebol 2D no Microsoft Paint.

## Requisitos

- Python 3.7 ou superior
- Microsoft Paint (incluído no Windows)
- Bibliotecas Python listadas em `requirements.txt`

## Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Configuração

**IMPORTANTE**: Antes de executar, edite o arquivo `automacao_paint.py` e altere a variável `NOME_COMPLETO` na linha 15 e na função `main()` com o seu nome completo.

## Execução

Execute o script:
```bash
python automacao_paint.py
```

## Funcionalidades

O script executa automaticamente:

1. **Inicialização do Ambiente**:
   - Abre o Microsoft Paint
   - Maximiza a janela (ALT + ESPAÇO + X)

2. **Execução Gráfica**:
   - Desenha um campo de futebol completo com:
     - Campo verde (retângulo)
     - Linhas brancas de marcação
     - Círculo central
     - Áreas de gol
     - Linhas laterais e de fundo

3. **Assinatura Digital**:
   - Insere seu nome completo no desenho

4. **Persistência de Dados**:
   - Salva o arquivo automaticamente na pasta `C:\Atividade1`
   - Nome do arquivo: `[Seu_Nome_Completo].png`

## Calibração de Coordenadas

Se as ferramentas não estiverem sendo selecionadas corretamente (devido a diferentes resoluções de tela ou versões do Paint), use o script de calibração:

```bash
python calibrar_coordenadas.py
```

Este script ajuda a encontrar as coordenadas corretas das ferramentas no seu sistema. Após calibrar, atualize as coordenadas no arquivo `automacao_paint.py`.

## Observações

- O script usa coordenadas aproximadas que podem precisar de ajuste dependendo da resolução da tela
- Certifique-se de que a pasta `C:\Atividade1` existe antes de executar
- Durante a execução, mantenha o mouse nas bordas da tela para ativar o failsafe (segurança do PyAutoGUI)
- Se o Paint não abrir automaticamente, verifique se o caminho `mspaint.exe` está no PATH do sistema
- O script foi testado no Paint do Windows 10/11. Versões diferentes podem precisar de ajustes

## Solução de Problemas

### As ferramentas não estão sendo selecionadas corretamente
- Use o script `calibrar_coordenadas.py` para encontrar as coordenadas corretas
- Ajuste as coordenadas na função `encontrar_ferramenta_por_cor()` no arquivo `automacao_paint.py`

### O arquivo não está sendo salvo
- Verifique se a pasta `C:\Atividade1` existe e tem permissões de escrita
- Certifique-se de que o nome do arquivo não contém caracteres inválidos
- Tente salvar manualmente para verificar se há algum problema com o Paint

### As cores não estão corretas
- Ajuste as coordenadas da paleta de cores na função `selecionar_cor()`
- Use o script de calibração para encontrar a posição correta das cores

## Estrutura do Projeto

```
Atividade1/
├── automacao_paint.py        # Script principal de automação
├── calibrar_coordenadas.py   # Script auxiliar para calibração
├── requirements.txt          # Dependências do projeto
└── README.md                # Este arquivo
```

