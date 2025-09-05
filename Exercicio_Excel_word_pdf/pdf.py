from reportlab.pdfgen import canvas


# Criar um novo PDF

c = canvas.Canvas("comprovante_relatorio.pdf")


# Inserir texto

c.setFont("Helvetica-Bold", 16)

c.drawString(100, 750, "Confirmação de Geração de Relatório")


c.setFont("Helvetica", 12)

c.drawString(100, 720, "O relatório semanal de vendas foi gerado com sucesso.")


# Salvar o PDF

c.save()

print("Comprovante gerado com sucesso!")