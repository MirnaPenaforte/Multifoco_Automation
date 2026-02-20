import pandas as pd
from core.transformer import transform_vendas
from core.Col_quantidadeVendasEANs import agrupar_vendas
from core.Col_estoque import buscar_ultimo_estoque
from core.Col_faturamento_total import calcular_faturamento_por_ean
from core.Col_Custo import buscar_preco_custo
from core.Col_data_entrada import buscar_ultima_data_entrada
from core.Col_data_validade import buscar_data_validade
from utils.formatter import aplicar_layout_final
from utils.exporter import exportar_para_excel
from utils.storage_manager import gerenciar_armazenamento

def processar_relatorio_completo(arquivo_path):
    
    #Orquestra todos os módulos de cálculo e gera o arquivo final.
    
    # 1. Transformação Inicial
    df_inicial = transform_vendas(arquivo_path)
    if df_inicial is None: return None

    # 2. Execução dos Módulos de Cálculo
    print("Executando módulos de cálculo...")
    df_vendas    = agrupar_vendas(df_inicial)
    df_estoque   = buscar_ultimo_estoque(df_inicial)
    df_faturam   = calcular_faturamento_por_ean(df_inicial)
    df_custo     = buscar_preco_custo(df_inicial)
    df_data_ent  = buscar_ultima_data_entrada(df_inicial)
    df_validade  = buscar_data_validade(df_inicial)
    
    processos = [df_vendas, df_estoque, df_faturam, df_custo, df_data_ent, df_validade]
    
    if all(p is not None for p in processos):
        print("Unindo dados consolidados...")
        
        # Merge Encadeado
        df_final = pd.merge(df_vendas, df_estoque, on='Código EAN', how='left')
        df_final = pd.merge(df_final, df_faturam, on='Código EAN', how='left')
        df_final = pd.merge(df_final, df_custo,   on='Código EAN', how='left')
        df_final = pd.merge(df_final, df_data_ent, on='Código EAN', how='left')
        df_final = pd.merge(df_final, df_validade, on='Código EAN', how='left')
        
        df_pronto = aplicar_layout_final(df_final)

        if df_pronto is not None:
            # Gestão de pastas e exportação
            gerenciar_armazenamento(diretorio="output", limite=2)
            return exportar_para_excel(df_pronto, diretorio="output")
            
    print("Falha detectada em um ou mais módulos de cálculo.")
    return None