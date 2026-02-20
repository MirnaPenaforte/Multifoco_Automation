import pandas as pd

def buscar_data_validade(df):

    #Busca data de Validade pela mais recente por EAN, !Necessario ajuste para o nome que estiver na planilha!
    try:
        col_ean = 'Código EAN'
        col_origem = 'VALIDADE'
        col_destino = 'Data Validade'


        df[col_origem] = pd.to_datetime(df[col_origem], errors='coerce')

        df_ordenado = df.sort_values(by=[col_ean, col_origem], ascending=True)

        df_ordenado[col_origem] = df_ordenado[col_origem].dt.strftime('%d/%m/%Y')

       
        df_validade = df_ordenado.drop_duplicates(subset=[col_ean], keep='last')
        
      
        return df_validade[[col_ean, col_origem]].rename(columns={col_origem: col_destino})

    except Exception as e:
        print(f"❌ Erro ao buscar validade: {e}")
        return None