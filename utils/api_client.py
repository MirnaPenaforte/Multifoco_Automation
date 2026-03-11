# import os
# from config.settings import Settings
# from config.token import obter_sessao_autenticada

# def enviar_relatorio_api(caminho_arquivo):
#     # 1. Obtém a SESSÃO (que já contém os cookies de login)
#     session = obter_sessao_autenticada()
    
#     if not session:
#         return False

#     try:
#         payload = {
#             Settings.FIELD_DISTRIBUIDOR: Settings.DISTRIBUIDOR_ID,
#             Settings.FIELD_REPRESENTANTE: Settings.REPRESENTANTE_ID
#         }

#         nome_ficheiro = os.path.basename(caminho_arquivo)


#         with open(caminho_arquivo, 'rb') as f:
#             ficheiros = {
#                 Settings.FIELD_ARQUIVO: (nome_ficheiro, f, 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
#             }

#             print(f"Enviando arquivo")
            
#             # Usamos session.post em vez de requests.post
#             response = session.post(
#                 Settings.VENDAS_URL,
#                 data=payload,
#                 files=ficheiros,
#                 timeout=Settings.NETWORK_TIMEOUT
#             )

#         if response.status_code in [200, 201, 207]:
#             print(f"Sucesso. API processou o arquivo.")
#             return True
#         else:
#             print(f"Erro no Upload ({response.status_code}): {response.text}")
#             return False

#     except Exception as e:
#         print(f"Erro técnico: {e}")
#         return False