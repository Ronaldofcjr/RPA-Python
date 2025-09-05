import pyautogui

pyautogui.alert("Aula de RPA")

idade = pyautogui.prompt("Informe sua idade: ")
idade = int(idade)

if idade < 18:
    pyautogui.alert("Menor de idade")
else:
    pyautogui.alert("Maior de idade")

pyautogui.alert("Fim do programa")

