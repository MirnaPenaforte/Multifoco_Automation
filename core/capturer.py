import os
from config.settings import Settings
from utils.storage_manager import gerenciar_armazenamento

def get_local_file():
    
    #Gerencia a limpeza e retorna o arquivo mais recente da pasta imports.

    path = Settings.IMPORTS_DIR
    
    # 1. Chama a função de armazenamento para manter apenas os 3 últimos
    # Usamos o limite configurado no Settings para ser profissional
    gerenciar_armazenamento(path, limite=Settings.MAX_FILES_RETAINED)
    
    # 2. Lista os arquivos restantes
    files = [
        os.path.join(path, f) for f in os.listdir(path) 
        if f.endswith(('.xlsx', '.xls'))
    ]

    if not files:
        print("Pasta imports vazia. Aguardando novos arquivos.")
        return None

    # 3. Retorna o mais recente
    latest_file = max(files, key=os.path.getmtime)
    print(f"Captura: {os.path.basename(latest_file)} selecionado para processamento.")
    return latest_file