from utils import extrair_texto_pdf, salvar_texto_como_pdf, salvar_texto_como_docx
from optimizer import gerar_curriculo_otimizado

if __name__ == "__main__":
    caminho_pdf_entrada = "curriculo.pdf"
    caminho_pdf_saida_pdf = "curriculo_otimizado.pdf"
    caminho_doc_saida = "curriculo_otimizado.docx"

    assistant_id = "xxxx"

    print("📥 Lendo currículo original...")
    texto = extrair_texto_pdf(caminho_pdf_entrada)

    print("🤖 Enviando para Dra. Aurora otimizar...")
    texto_otimizado = gerar_curriculo_otimizado(assistant_id, texto)

    print("📄 Salvando currículo otimizado em PDF...")
    salvar_texto_como_pdf(texto_otimizado, caminho_pdf_saida_pdf)

    print("📄 Salvando currículo otimizado em DOCX editável...")
    salvar_texto_como_docx(texto_otimizado, caminho_doc_saida)

    print(f"✅ Currículos otimizados salvos em: {caminho_pdf_saida_pdf} e {caminho_doc_saida}")
