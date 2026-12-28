def classificar_documento(texto):

    texto = texto.lower()

    if "procuração" in texto:
        return "Procuração"

    elif "sentença" in texto:
        return "Sentença"

    elif "petição" in texto:
        return "Petição"

    elif "contrato" in texto:
        return "Contrato"

    else:
        return "Não foi possível classificar o documento. Por favor, verifique o conteúdo do arquivo."