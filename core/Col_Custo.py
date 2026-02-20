import pandas as pd

def buscar_preco_custo(df):
    
    #Captura o preço de custo da última entrada por Código EAN. Necessario ajuste para o nome que estiver na planilha

    try:
        col_ean = 'Código EAN'
        col_custo = 'CUSTO' 

        print(f"Buscando preços de custo (coluna {col_custo})...")

        # Garantir que a coluna existe antes de processar
        if col_custo not in df.columns:
            print(f"Erro: Coluna '{col_custo}' não encontrada na planilha!")
            return None

    
        if df[col_custo].dtype == object:
            df[col_custo] = df[col_custo].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
        
        df[col_custo] = pd.to_numeric(df[col_custo], errors='coerce').fillna(0)

        # Ultima ocorrência
        df_custo = df.drop_duplicates(subset=[col_ean], keep='last')
        
        # Renomeando
        return df_custo[[col_ean, col_custo]].rename(columns={col_custo: 'Preço Custo'})

    except Exception as e:
        print(f"Erro ao buscar preço de custo: {e}")
        return None