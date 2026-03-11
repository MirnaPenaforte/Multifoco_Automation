import os
import pandas as pd
from core.read_Csv import ler_csv_sem_header
from core.Col_estoque import processar_estoque_agrupado
from core.Col_data_validade import processar_validade_estoque
from core.Col_Custo import extrair_preco_custo
from core.Col_Mes_atual import agrupar_vendas
from core.Col_faturamento_total import calcular_faturamento_atual
from core.Col_data_entrada import preencher_data_entrada
# Importação do exportador que agora contém a lógica de storage
from utils.exporter_excel import gerar_relatorio_vendas 
from utils.controler_import import arquivar_arquivos_importacao

def main():
    diretorio_imports = 'imports'
    path_vendas = os.path.join(diretorio_imports, 'VENDA.csv')
    path_estoque = os.path.join(diretorio_imports, 'ESTOQUE.csv')

    df_vendas_bruto = ler_csv_sem_header(path_vendas)
    df_estoque_bruto = ler_csv_sem_header(path_estoque)

    if df_vendas_bruto is not None and df_estoque_bruto is not None:
        print(f"✅ Arquivos carregados com sucesso.")

        # --- BACKUP DIÁRIO DE IMPORTAÇÕES ---
        print("Iniciando rotina de backup dos arquivos importados do dia...")
        arquivar_arquivos_importacao(diretorio_imports)

        # --- PROCESSAMENTOS INDIVIDUAIS ---
        estoque_final = processar_estoque_agrupado(df_estoque_bruto.copy())
        custo_final = extrair_preco_custo(df_estoque_bruto.copy())
        validade_final = processar_validade_estoque(df_estoque_bruto.copy())
        
        vendas_final = agrupar_vendas(df_vendas_bruto.copy())
        faturamento_final = calcular_faturamento_atual(df_vendas_bruto.copy())

        # --- CONSOLIDAÇÃO FINAL ---
        try:
            # 1. União dos dados pelo EAN
            df_final = pd.merge(estoque_final, custo_final, on='EAN', how='left')
            df_final = pd.merge(df_final, validade_final, on='EAN', how='left')
            df_final = pd.merge(df_final, vendas_final, on='EAN', how='left')
            df_final = pd.merge(df_final, faturamento_final, on='EAN', how='left')

            # 2. Adicionar Data de Entrada (dd/mm/aa)
            df_final = preencher_data_entrada(df_final)

            # 3. Limpeza de Nulos e Tipagem
            colunas_numericas = ['Estoque', 'Preço Custo', 'Mês Atual', 'Faturamento Atual']
            df_final[colunas_numericas] = df_final[colunas_numericas].fillna(0)
            
            # Garantir formato inteiro para colunas de contagem e custo
            df_final['Estoque'] = df_final['Estoque'].astype(int)
            df_final['Mês Atual'] = df_final['Mês Atual'].astype(int)
            df_final['Preço Custo'] = df_final['Preço Custo'].fillna("0,00")

            # --- EXPORTAÇÃO E GESTÃO DE ARQUIVOS (Output) ---
            # Esta função cria as colunas vazias, salva na pasta /output 
            # e remove os arquivos mais antigos mantendo apenas os 4 últimos.
            gerar_relatorio_vendas(df_final)
            
            print("\n--- Fluxo finalizado: Relatório gerado e pasta /output organizada ---")
            
        except Exception as e:
            print(f"❌ Erro crítico no processamento final: {e}")
    else:
        print("❌ Erro fatal: Verifique se os arquivos VENDA.csv e ESTOQUE.csv estão na pasta /imports.")

if __name__ == "__main__":
    main()