import pandas as pd

def calcular_faturamento_por_ean(df):

    #Soma o valor de Venda Líquida para cada EAN. !Necessario ajuste para o nome que estiver na planilha!

    try:
        col_ean = 'Código EAN'
        col_valor = 'Venda Líquida(R$)'
        col_resultado = 'Faturamento Atual'

        print(f"Calculando faturamento por produto")

        if df[col_valor].dtype == object:
  
            df[col_valor] = df[col_valor].str.strip()
   
            df[col_valor] = df[col_valor].str.replace('.', '', regex=False).str.replace(',', '.', regex=False)

            df[col_valor] = pd.to_numeric(df[col_valor], errors='coerce').fillna(0)


        df_faturamento = df.groupby(col_ean)[col_valor].sum().reset_index()


        df_faturamento[col_valor] = df_faturamento[col_valor].round(2)

        df_faturamento = df_faturamento.rename(columns={col_valor: col_resultado})
        
        return df_faturamento

    except Exception as e:
        print(f"Erro ao calcular faturamento: {e}")
        return None