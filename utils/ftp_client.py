# import ftplib
# import os
# from config.settings import Settings

# def buscar_arquivo_ftp():
    
#     #Realiza o download do arquivo mais recente do servidor FTP.

#     try:
#         print(f"Conectando ao FTP: {Settings.FTP_HOST}")
        
#         with ftplib.FTP(Settings.FTP_HOST) as ftp:
#             ftp.login(user=Settings.FTP_USER, passwd=Settings.FTP_PASS)
            
#             # Obtém lista de arquivos
#             arquivos = ftp.nlst()
#             planilhas = [f for f in arquivos if f.endswith('.xlsx')]
            
#             if not planilhas:
#                 return None

#             # Seleciona o mais recente (por nome ou data se o servidor suportar MLSD)
#             arquivo_remoto = sorted(planilhas)[-1]
#             caminho_local = os.path.join(Settings.IMPORTS_DIR, arquivo_remoto)

#             print(f"Baixando {arquivo_remoto}...")
#             with open(caminho_local, 'wb') as f:
#                 ftp.retrbinary(f"ok {arquivo_remoto}", f.write)
            
#             return caminho_local

#     except Exception as e:
#         print(f"Erro na operação FTP: {e}")
#         return None