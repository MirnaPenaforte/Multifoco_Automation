import pandas as pd

def aplicar_layout_final(df_consolidado):
    try:
        #Traduzimos os nomes internos para os nomes do relatorio
        mapeamento = {
            'Código EAN': 'EAN',
            'CUSTO': 'Preço Custo',
            'ESTOQUE': 'Estoque',
            'Dat Entrada':'Data Entrada',
            'VALIDADE': 'Data Validade',
            'Venda Líquida(R$)': 'Faturamento Atual',
            'Qtd Venda': 'Mes Atual'
        
        }
        
       
        df_consolidado = df_consolidado.rename(columns=mapeamento)

        colunas_final = [
            'EAN', 'Descrição', 'Data Entrada', 'Data Validade', 
            'Mês -3', 'Mês -2', 'Mês -1', 'Mês Atual', 
            'Estoque', 'Faturamento Atual', 'Faturamento M-1', 
            'Preço Custo', 'Transito', 'Pendencia'
        ]

     
        for col in colunas_final:
            if col not in df_consolidado.columns:
                df_consolidado[col] = ""

        #Formata o EAN e reordena
        df_consolidado['EAN'] = df_consolidado['EAN'].astype(str)
        return df_consolidado[colunas_final]

    except Exception as e:
        print(f"Erro no formatador: {e}")
        return None