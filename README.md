# 🎧 Audio Reaction Visualizer

Este é um projeto simples em Python que explora conceitos básicos de processamento de áudio em tempo real. Ele captura o áudio do microfone, calcula o volume com base no RMS (Root Mean Square) e exibe uma visualização textual simples no terminal.

## 💡 Funcionalidades

- Captura de áudio em tempo real usando a biblioteca `sounddevice`
- Cálculo do volume via RMS
- Suavização do volume com fator de interpolação exponencial
- Visualização no terminal com barras dinâmicas

## 📋 Requisitos

- Python 3.7+
- `sounddevice`
- `numpy`

## ▶️ Como usar

1. Instale as dependências:

    ```bash
    pip install sounddevice numpy
    ```

2. Execute o script:

   ```bash
   python main.py
   ```

3. Fale perto do microfone e observe a barra de volume no terminal.

## 🛠️ Etapas planejadas

- [x] Captura de áudio em tempo real
- [x] Cálculo do volume com RMS
- [x] Suavização do volume
- [x] Visualização no terminal
- [ ] Análise de frequência com FFT
- [ ] Visualização gráfica
