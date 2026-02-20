import pandas as pd
from datetime import datetime
import os

def exportar_para_excel(df, diretorio="output"):
    #funçao que exporta os dados processados para outra planilha excel
    try:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome_arquivo = os.path.join(diretorio, f"relatorio_{timestamp}.xlsx")

        df.to_excel(nome_arquivo, index=False, engine='openpyxl')
        
        print(f"Arquivo gerado em: {nome_arquivo}")
        return nome_arquivo

    except Exception as e:
        print(f"Erro na exportação: {e}")
        return None