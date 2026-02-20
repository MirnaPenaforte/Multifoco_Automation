import pandas as pd

#essa função captura apenas o último saldo de estoque registrado para cada EAN. !Necessario ajuste para o nome que estiver na planilha!
    

def buscar_ultimo_estoque(df, col_ean='Código EAN', col_estoque='ESTOQUE'):
    
    
    try:
    
        df[col_estoque] = pd.to_numeric(df[col_estoque], errors='coerce').fillna(0)
        
      
        df_estoque = df.drop_duplicates(subset=[col_ean], keep='last')
        return df_estoque[[col_ean, col_estoque]]
    
    except Exception as e:
        print(f"Erro na função isolada de estoque: {e}")
        return None
