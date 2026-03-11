import pandas as pd
import glob
import os

# Simulando a função que você pediu

def preencher_data_entrada(df_final):
    # 1. Obter arquivo antigo
    diretorio_saida = 'output'
    padrao = os.path.join(diretorio_saida, "*.xlsx")
    arquivos = glob.glob(padrao)

    if not arquivos:
        # Primeiro arquivo sendo gerado
        print("Nenhum arquivo anterior encontrado. Colocando data atual em todos.")
        df_final['Data Entrada'] = pd.Timestamp.now().strftime('%d/%m/%Y')
        return df_final

    arquivos.sort(key=os.path.getmtime)
    arquivo_antigo = arquivos[-1] # O mais recente que existe, considerado como 'anterior' para comparação
    
    # Se estou gerando no mesmo momento, devo desconsiderar o arquivo que acabou de ser gerado
    # Vou pegar o arquivo_antigo e carregar
    df_antigo = pd.read_excel(arquivo_antigo)
    
    # 2. Ler estoque.csv para entender lotes
    # "Em ESTOQUE.csv lote esta na coluna 3, indece [2] e estoque esta na coluna 5 indice [4]"
    df_estoque = pd.read_csv('imports/ESTOQUE.csv', header=None, sep=';', dtype=str)
    
    INDICE_EAN = 1
    INDICE_LOTE = 2
    INDICE_ESTOQUE = 4
    
    print("ESTOQUE COLUNAS", df_estoque.columns)
    # Lógica que precisamos construir: a quantidade de estoque subiu COM a entrada de um lote diferente
    # Precisamos comparar os lotes de de cada EAN antes e agora, ou precisamos ver se no estoque atual tem algum lote
    # O user diz: "verifica se o estoque subio com a entrada de um lote diferente. se isso aconteceu atualiza a data de entrada para o dia atual"
    
    # Como o arquivo xlsx não tem colunas de lotes, só podemos saber se a quantidade subiu?
    # O user quer olhar para o arquivo ESTOQUE.csv, onde ele tem os lotes.
    
    # Precisamos pensar como ele descobre que "o lote entrou hoje"
    # Se não temos o "ESTOQUE.csv" de ontem para comparar com o "ESTOQUE.csv" de hoje, como ele sabe?
    # Entendi. A rotina vai comparar o estoque atual (soma) com o estoque_anterior do arquivo xlsx gerado.
    # Mas como validaremos se é um lote diferente? Essa é a questão principal.
