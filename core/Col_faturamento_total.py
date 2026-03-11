import pandas as pd

def calcular_faturamento_atual(df_vendas):
    """
    Soma a quantidade total por EAN e multiplica pelo ÚLTIMO preço encontrado.
    Gera a coluna 'Faturamento Atual'.
    """
    INDICE_EAN = 7       # Coluna 8
    INDICE_QTD = 5       # Coluna 6
    INDICE_PRECO_UN = 6  # Coluna 7

    try:
        # 1. Limpeza inicial do EAN
        df_vendas[INDICE_EAN] = df_vendas[INDICE_EAN].astype(str).str.strip()

        # 2. Tratamento Numérico
        # Quantidade como Inteiro
        df_vendas[INDICE_QTD] = pd.to_numeric(df_vendas[INDICE_QTD], errors='coerce').fillna(0).astype('int64')
        
        # Preço como Float (tratando o formato 25,10)
        df_vendas[INDICE_PRECO_UN] = (
            df_vendas[INDICE_PRECO_UN]
            .astype(str)
            .str.replace('.', '', regex=False)
            .str.replace(',', '.', regex=False)
        )
        df_vendas[INDICE_PRECO_UN] = pd.to_numeric(df_vendas[INDICE_PRECO_UN], errors='coerce').fillna(0.0)

        # 3. Agrupamento com Duas Operações (Soma e Último)
        # Agrupamos por EAN: Somamos a Qtd e pegamos o último preço
        df_agrupado = df_vendas.groupby(INDICE_EAN).agg({
            INDICE_QTD: 'sum',
            INDICE_PRECO_UN: 'last'
        }).reset_index()

        # 4. Cálculo do Faturamento
        # Faturamento = Soma das Qtds * Último Preço
        df_agrupado['Faturamento Atual'] = df_agrupado[INDICE_QTD] * df_agrupado[INDICE_PRECO_UN]

        # 5. Seleção Final
        # Retornamos apenas o EAN e o Faturamento para o merge no main
        df_final = df_agrupado[[INDICE_EAN, 'Faturamento Atual']]
        df_final.columns = ['EAN', 'Faturamento Atual']

        return df_final

    except Exception as e:
        print(f"❌ Erro ao calcular faturamento agrupado: {e}")
        return None 