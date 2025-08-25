# Etapas
# 1. Captura do áudio (arquivo ou buffer em tempo real)
# 2. Processamento do áudio (RMS para volume, FFT para separar frequências)
# 3. Visualização (gráficos em tempo real)
# 4. Integração com hardware (LEDs, motores, etc.)

import sounddevice as sd
import numpy as np

smoothed_volume = 0.0  # Valor inicial do volume suavizado
smoothing_factor = 0.8  # Fator de suavização (0 a 1)


def print_volume(indata: np.ndarray, frames, time, status):
    """
    Esta função será chamada para cada novo buffer de áudio.
    """
    global smoothed_volume  # Usamos a variável global para manter o estado entre chamadas

    raw_volume = np.sqrt(np.mean(indata**2))  # Cálculo do RMS
    target_volume = np.sqrt(raw_volume)  # Raiz quadrada para ajustar a percepção

    # Atualiza o valor de 'smoothed_volume' aplicando uma interpolação
    # exponencial entre o valor atual e o 'target_volume', controlada por
    # 'smoothing_factor'.
    # Isso suaviza mudanças bruscas, criando uma transição gradual.
    smoothed_volume = (
        smoothed_volume + (target_volume - smoothed_volume) * smoothing_factor
    )

    # Visualização simples no terminal
    bar_width = 50
    filled_blocks = int(smoothed_volume * bar_width)
    bar = "█" * filled_blocks + "-" * (bar_width - filled_blocks)

    print(f"\rVolume: [{bar}]", end="")


with sd.InputStream(callback=print_volume):
    print("O programa está escutando. Pressione Ctrl+C para parar.")

    while True: # Mantém o programa rodando
        pass # Espera por interrupção do usuário (Ctrl+C)
