from fastapi import FastAPI, UploadFile, File, HTTPException
from app.banco import criar_tabela, salvar_documento, listar_documentos, buscar_documento_por_id
import fitz
import os
import shutil

from app.classificador import classificar_documento

from app.extrator import extrair_informacoes 

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = FastAPI(
    title="Flow Automation",
    description="Automação inteligente de documentos",
    version="1.0.0"
)

criar_tabela()

@app.get("/")
def home():
    return {
        "projeto": "Flow Automation",
        "status": "Online"
    }

@app.get("/documentos")
def consultar_documentos():

    documentos = listar_documentos()

    return {
        "total": len(documentos),
        "documentos": documentos
    }

@app.get("/documentos/{documento_id}")
def consultar_documento(documento_id: int):

    documento = buscar_documento_por_id(documento_id)

    if documento:
        return documento
    else:
        raise HTTPException(
            status_code=404,
            detail="Documento não encontrado, tente novamente."
        )

@app.post("/documentos/upload")
async def upload_documento(arquivo: UploadFile = File(...)):

    if not arquivo.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Envie somente arquivos em formato PDF."
        )

    nome_arquivo = os.path.basename(arquivo.filename)
    caminho = os.path.join(UPLOAD_DIR, nome_arquivo)

    with open(caminho, "wb") as documento:
        shutil.copyfileobj(arquivo.file, documento)

    try:
        pdf = fitz.open(caminho)

        paginas = len(pdf)
        texto = ""

        for pagina in pdf:
            texto += pagina.get_text()

        pdf.close()

    except Exception:
        if os.path.exists(caminho):
            os.remove(caminho)

        raise HTTPException(
            status_code=400,
            detail="Não foi possível ler o PDF."
        )
    
    tipo_documento = classificar_documento(texto)
    informacoes = extrair_informacoes(texto)
    salvar_documento(nome_arquivo, tipo_documento, informacoes)

    return {
        "arquivo": nome_arquivo,
        "tipo_documento": tipo_documento,
        "paginas_processadas": paginas,
        "informacoes_extraidas": informacoes,
        "texto_extraido": texto[:3000]
    }

