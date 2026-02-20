import pandas as pd

def transform_vendas(file_path):
    try:
        #Essa função encontra e le o cabeçalho da planiha excel, mostrando os nomes de cada coluna
        df = pd.read_excel(file_path, engine='openpyxl', header=0)

        df = df.dropna(how='all', axis=1)

        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

        df.columns = [str(c).strip() for c in df.columns]

        print(f"Cabeçalho carregado da linha 1.")

        return df

    except Exception as e:
        print(f"Falha ao processar planilha na linha 1: {e}")
        return None