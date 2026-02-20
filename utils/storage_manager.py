import os
import glob

def gerenciar_armazenamento(diretorio, limite=3):
    
    #Mantém apenas os 3 arquivos mais recentes em um diretório específico.

    try:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)
            return

        # Busca apenas arquivos Excel
        arquivos = glob.glob(os.path.join(diretorio, "*.xlsx"))
        # Ordena: Mais antigo primeiro
        arquivos.sort(key=os.path.getmtime)

        while len(arquivos) > limite:
            arquivo_antigo = arquivos.pop(0)
            os.remove(arquivo_antigo)
            print(f"Limpeza: {os.path.basename(arquivo_antigo)} removido para poupar espaço.")

    except Exception as e:
        print(f"Falha ao gerenciar armazenamento em {diretorio}: {e}")