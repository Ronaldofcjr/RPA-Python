import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

try:
    print("Aguarde... Seu email está sendo enviado.")
    #Configurações do servidor de e-mail

    servidor_email = smtplib.SMTP('smtp.gmail.com', 587)
    servidor_email.starttls()
    #

    servidor_email.login('ronaldo.cavalcante94@gmail.com', 'xwki bafu sgxy ljjl')

    #MONTAR O E-MAIL

    remetente = 'ronaldo.cavalcante94@gmail.com'
    destinatarios = ['ronaldo.cavalcante@aluno.faculdadeimpacta.com.br']
    mensagem = MIMEMultipart()
    mensagem['From'] = remetente
    mensagem['To'] = ", ".join(destinatarios)
    mensagem['Subject'] = "Teste de envio com Python"

    corpo = "Olá, este é um e-mail de teste enviado com Python."
    mensagem.attach(MIMEText(corpo, 'plain'))

    #Envio

    servidor_email.sendmail(remetente, destinatarios, mensagem.as_string())
    
    print("E-mail enviado com sucesso!")

except Exception as e:
    print(f"Erro ao enviar o e-mail: {e}")
