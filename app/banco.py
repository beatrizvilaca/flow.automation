import sqlite3
import os

# localização do banco de dados
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #abspath para obter caminho do arquivo/ dirname retorna pasta que contem arquivo
CAMINHO_BANCO = os.path.join(BASE_DIR, "flowautomation.db") #join junta partes do caminho

def criar_tabela():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_arquivo TEXT NOT NULL,
            tipo_documento TEXT,
            data_processamento DATETIME DEFAULT CURRENT_TIMESTAMP,
            informacoes_extraidas TEXT
        )
    ''')    
    conexao.commit()

    conexao.close()

def salvar_documento(nome_arquivo, tipo_documento, informacoes):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        INSERT INTO documentos (
            nome_arquivo, 
            tipo_documento, 
            informacoes_extraidas
        )
        VALUES (?, ?, ?)
    """, (
        nome_arquivo, 
        tipo_documento, 
        str(informacoes)
    ))
    conexao.commit()
    
    conexao.close()

def listar_documentos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT * FROM documentos
    """)
    documentos = cursor.fetchall()
    conexao.close()
    return [dict(documento) for documento in documentos]

def buscar_documento_por_id(documento_id):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    cursor = conexao.cursor()
    cursor.execute("""
        SELECT * FROM documentos WHERE id = ?
    """, (documento_id,))
    documento = cursor.fetchone()
    conexao.close()

    if documento:
        return dict(documento)
    else:
        return None

def contar_documentos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM documentos
    """)

    total = cursor.fetchone()[0]
    conexao.close()

    return total

def contar_procuracoes():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM documentos WHERE tipo_documento = ?
    """, ('Procuração',))
    total = cursor.fetchone()[0]
    conexao.close()

    return total

def contar_contratos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM documentos WHERE tipo_documento = ?
    """, ('Contrato',))
    total = cursor.fetchone()[0]
    conexao.close()

    return total

def contar_peticoes():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM documentos WHERE tipo_documento = ?
    """, ('Petição',))
    total = cursor.fetchone()[0]
    conexao.close()

    return total

def contar_sentencas():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM documentos WHERE tipo_documento = ?
    """, ('Sentença',))
    total = cursor.fetchone()[0]
    conexao.close()

    return total

def pesquisar_documentos(termo):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    conexao.row_factory = sqlite3.Row
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM documentos WHERE nome_arquivo LIKE ? OR tipo_documento LIKE ?
    """, (f"%{termo}%", f"%{termo}%"))
    documentos = cursor.fetchall()
    conexao.close()

    return [dict(documento) for documento in documentos]

def apagar_documento(documento_id):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM documentos WHERE id = ?",
        (documento_id,)
    )

    conexao.commit()
    conexao.close()