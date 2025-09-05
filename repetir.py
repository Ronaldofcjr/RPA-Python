import pyautogui
import time
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

#contagem de 1 ate 10 que aguarde 0,5 antes de mostrar o prox

for i in range(1, 11):
    
    #pyautogui.alert(f'Numero gerado: {i}')
    print(f'Numero gerado: {i}')
    time.sleep(0.5)

