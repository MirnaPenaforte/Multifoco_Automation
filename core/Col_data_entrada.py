import pandas as pd

def buscar_ultima_data_entrada(df):

    #Procura pela data de entrada mais recente, por EAN !Necessario ajuste para o nome que estiver na planilha!
    try:
        col_ean = 'Código EAN'
        col_origem = 'DAT ENTRADA'
        col_destino = 'Data Entrada'

        df[col_origem] = pd.to_datetime(df[col_origem], errors='coerce')

        df_ordenado = df.sort_values(by=[col_ean, col_origem], ascending=True)

        #Padrão BR(Dia/Mês/Ano)
        
        df_ordenado[col_origem] = df_ordenado[col_origem].dt.strftime('%d/%m/%Y')

        #Remove duplicatas mantendo a última encontrada
        df_validade = df_ordenado.drop_duplicates(subset=[col_ean], keep='last')
        
        
        return df_validade[[col_ean, col_origem]].rename(columns={col_origem: col_destino})

    except Exception as e:
        print(f"Erro ao buscar validade: {e}")
        return None