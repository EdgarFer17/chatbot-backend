import fitz  # PyMuPDF
import os

def extrai_texto_de_pdf(pdf_path):
    
    #Extrai o texto de todas as páginas de um arquivo PDF.

    #Args:
        #pdf_path (str): O caminho para o arquivo PDF.

    #Returns:
        #str: Uma string contendo o texto extraído do PDF.
    
    if not os.path.exists(pdf_path):
        print(f"Arquivo não encontrado: {pdf_path}")
        return None

    all_text = ""
    try:
        pdf_document = fitz.open(pdf_path)
        
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            
            page_text = page.get_text("text") # type: ignore
            all_text += page_text
        
        pdf_document.close()
        print(f"Texto extraído com sucesso de {pdf_path}")
        return all_text
    
    except Exception as e:
        print(f"Ocorreu um erro ao processar o PDF: {e}")
        return None