import pandas as pd

def agrupar_vendas(df_vendas):
    """
    Soma as vendas da Coluna 6 (índice 5) por EAN (índice 7).
    Força a limpeza de strings para garantir que '5' vire 5 antes da soma.
    """
    INDICE_EAN = 7     
    INDICE_VALOR = 5   

    try:
        # 1. Limpeza do EAN (Essencial para o groupby encontrar os pares)
        df_vendas[INDICE_EAN] = df_vendas[INDICE_EAN].astype(str).str.strip()

        # 2. Limpeza e Conversão do Valor
        # Mesmo sendo "inteiro", se vier como texto "5", precisamos limpar espaços
        # e garantir que o Pandas veja como número antes de somar.
        df_vendas[INDICE_VALOR] = (
            df_vendas[INDICE_VALOR]
            .astype(str)            # Força virar string para limpar
            .str.strip()            # Remove espaços " 5 " -> "5"
            .replace('', '0')       # Se estiver vazio, vira "0"
        )
        
        # Converte para numérico e garante que é int64
        df_vendas[INDICE_VALOR] = pd.to_numeric(df_vendas[INDICE_VALOR], errors='coerce').fillna(0).astype('int64')

        # 3. Agrupamento e Soma
        # O segredo: Garantimos que estamos somando uma coluna de inteiros
        df_agrupado = df_vendas.groupby(INDICE_EAN)[INDICE_VALOR].sum().reset_index()

        # 4. Renomeação e Garantia Final de Tipo
        df_agrupado.columns = ['EAN', 'Mês Atual']
        df_agrupado['Mês Atual'] = df_agrupado['Mês Atual'].astype('int64')

        return df_agrupado

    except Exception as e:
        print(f"❌ Erro crítico ao agrupar vendas: {e}")
        return None