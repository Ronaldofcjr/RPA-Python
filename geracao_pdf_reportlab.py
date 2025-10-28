#A biblioteca reportlab é uma ferramenta muito poderosa para quem deseja criar arquivos PDF diretamente pelo código em Python. Com ela, é possível gerar documentos de forma automatizada, personalizada e profissional, sem a necessidade de softwares como o Adobe Acrobat ou editores gráficos. O grande diferencial do reportlab é permitir que o conteúdo seja totalmente controlado por código, incluindo posicionamento de textos, fontes, tamanhos, cores e até elementos gráficos como formas e imagens.

#Criando um PDF simples

#Um exemplo básico é criar um documento com uma frase posicionada na página.

from reportlab.pdfgen import canvas

c = canvas.Canvas("meu_primeiro_pdf.pdf")    # Cria um novo arquivo PDF

c.drawString(100, 750, "Este é um PDF gerado com Python")

c.save()    # Salva o arquivo PDF


#Neste exemplo, usamos a função canvas.Canvas() para iniciar a criação do arquivo exemplo.pdf. A função drawString(x, y, texto) insere uma frase no local desejado, sendo que os valores de x e y definem a posição na página (em pontos, onde 1 ponto = 1/72 polegada).

