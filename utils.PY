import PyPDF2
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from docx import Document

def extrair_texto_pdf(caminho_pdf):
    with open(caminho_pdf, "rb") as arquivo:
        leitor = PyPDF2.PdfReader(arquivo)
        texto = ""
        for pagina in leitor.pages:
            texto += pagina.extract_text() + "\n"
        return texto


def salvar_texto_como_pdf(texto, caminho_saida):
    c = canvas.Canvas(caminho_saida, pagesize=A4)
    largura, altura = A4
    texto_obj = c.beginText(40, altura - 60)
    texto_obj.setFont("Helvetica", 11)

    for linha in texto.split("\n"):
        if len(linha) > 110:
            partes = [linha[i:i+110] for i in range(0, len(linha), 110)]
            for parte in partes:
                texto_obj.textLine(parte)
        else:
            texto_obj.textLine(linha)

    c.drawText(texto_obj)
    c.save()

def salvar_texto_como_docx(texto, caminho_saida):
    """
    Salva o texto fornecido em um arquivo .docx.
    Cada linha do texto vira um parágrafo no Word.
    """
    doc = Document()
    for linha in texto.split("\n"):
        if linha.strip():
            doc.add_paragraph(linha)
    doc.save(caminho_saida)