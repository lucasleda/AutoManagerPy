from fpdf import FPDF
import matplotlib.pyplot as plt

def gerar_grafico(df, caminho_img):
    df.groupby("Produto")["Valor"].sum().plot(kind="bar")
    plt.title("Vendas por Produto")
    plt.ylabel("Valor (R$)")
    plt.tight_layout()
    plt.savefig(caminho_img)
    plt.close()

def gerar_pdf(resumo, caminho_pdf, caminho_img):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Relatório de Vendas", ln=True, align="C")

    pdf.set_font("Arial", "", 12)
    for chave, valor in resumo.items():
        pdf.cell(0, 10, f"{chave}: {valor:.2f}", ln=True)

    pdf.image(caminho_img, x=10, y=None, w=180)
    pdf.output(caminho_pdf)
