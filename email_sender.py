import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv
import os

load_dotenv()

def enviar_email(caminho_pdf):
    remetente = os.getenv("EMAIL_REMETENTE")
    senha = os.getenv("SENHA_EMAIL")
    destino = os.getenv("EMAIL_DESTINO")

    msg = EmailMessage()
    msg["Subject"] = "Relatório de Vendas Automático"
    msg["From"] = remetente
    msg["To"] = destino
    msg.set_content("Segue em anexo o relatório de vendas gerado automaticamente.")

    with open(caminho_pdf, "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf", filename="relatorio.pdf")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(remetente, senha)
        smtp.send_message(msg)
