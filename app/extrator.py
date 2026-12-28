import re 

def extrair_informacoes(texto):
    informacoes = {}

    # Extrair Processo
    padrao_processo = r"\d{7}-\d{2}\.\d{4}\.\d\.\d{2}\.\d{4}"

    processos = re.findall(padrao_processo, texto)
    informacoes["processos"] = processos

    # Extrair Datas
    padrao_data = r"\b\d{2}/\d{2}/\d{4}\b"

    datas = re.findall(padrao_data, texto)

    informacoes["datas"] = datas

    # Extrair CNPJs
    padrao_cnpj = r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b"

    cnpjs = re.findall(padrao_cnpj, texto)
    informacoes["cnpjs"] = cnpjs

    return informacoes
