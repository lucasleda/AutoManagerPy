from data_handler import ler_csv, gerar_resumo
from pdf_generator import gerar_grafico, gerar_pdf
from email_sender import enviar_email

def main():
    caminho_csv = "vendas.csv"
    caminho_img = "grafico.png"
    caminho_pdf = "relatorio.pdf"

    df = ler_csv(caminho_csv)
    resumo = gerar_resumo(df)

    gerar_grafico(df, caminho_img)
    gerar_pdf(resumo, caminho_pdf, caminho_img)
    enviar_email(caminho_pdf)

    print("✅ Relatório gerado e enviado com sucesso!")

if __name__ == "__main__":
    main()
