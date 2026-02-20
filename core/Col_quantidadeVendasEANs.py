import pandas as pd

def agrupar_vendas(df):
    
    #Agrupa quantidade de vendas por EAN, !Necessario ajuste para o nome que estiver na planilha!
    try:
        col_ean = 'Código EAN'
        col_qtd = 'Qtd Venda'
        col_destino = 'Mês Atual'

        print(f"Somando vendas para a coluna {col_destino}")
        
        df[col_qtd] = pd.to_numeric(df[col_qtd], errors='coerce').fillna(0)

        df_vendas = df.groupby(col_ean)[col_qtd].sum().reset_index()        

        return df_vendas.rename(columns={col_qtd: col_destino})
        
        

    except Exception as e:
        print(f"Erro no agrupamento de vendas: {e}")
        return None