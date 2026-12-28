from fastapi import FastAPI, UploadFile, File, HTTPException
from app.banco import (
    criar_tabela,
    salvar_documento,
    listar_documentos,
    buscar_documento_por_id,
    contar_documentos,
    contar_contratos,
    contar_peticoes,
    contar_procuracoes,
    contar_sentencas,
    pesquisar_documentos,
    apagar_documento
) 
from fastapi import Request
from fastapi.responses import RedirectResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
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

templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")

criar_tabela()

@app.get("/")
def home(request: Request, id: int = None, termo: str = None):
    documentos = listar_documentos()
    total = contar_documentos()
    contratos = contar_contratos()
    peticoes = contar_peticoes()
    procuracoes = contar_procuracoes()
    sentencas = contar_sentencas()

    documento_pesquisado = None
    resultados = []

    if id is not None:
        documento_pesquisado = buscar_documento_por_id(id)

    if termo is not None and termo != "":
        if termo.isdigit():
            documento_pesquisado = buscar_documento_por_id(int(termo))
        else:
            resultados = pesquisar_documentos(termo)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "documentos": documentos,
            "total": total,
            "contratos": contratos,
            "peticoes": peticoes,
            "procuracoes": procuracoes,
            "sentencas": sentencas,
            "documento_pesquisado": documento_pesquisado,
            "resultados": resultados,
            "termo": termo
        }
    )

@app.get("/pesquisar")
def pesquisar_documento(id: int):
    documento = buscar_documento_por_id(id)

    if documento:
        return documento
    else:
        raise HTTPException(
            status_code=404,
            detail="Documento não encontrado."
        )

@app.get("/buscar")
def buscar_documentos(termo: str):
    documentos = pesquisar_documentos(termo)
    return documentos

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

    return RedirectResponse(url="/", status_code=303)

@app.get("/documentos/baixar/{nome_arquivo}")
def baixar_documento(nome_arquivo: str):
    caminho = os.path.join(UPLOAD_DIR, nome_arquivo)

    if not os.path.exists(caminho):
        raise HTTPException(status_code=404, detail="Arquivo não encontrado")

    return FileResponse(caminho, filename=nome_arquivo)

@app.post("/documentos/apagar/{documento_id}")
def excluir_documento(documento_id: int):
    apagar_documento(documento_id)
    
    return RedirectResponse(url="/", status_code=303)

