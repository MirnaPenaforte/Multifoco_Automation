from utils.ftp_client import buscar_arquivo_ftp
from core.capturer import get_local_file
from core.processor import processar_relatorio_completo
from utils.api_client import enviar_relatorio_api

def run():
    print("Iniciando Automação Multifoco...")
    
    # 1. Coleta Externa (FTP)
    #buscar_arquivo_ftp()

    # 2. Captura Local
    arquivo_bruto = get_local_file()
    if not arquivo_bruto:
        print("Abortando: Nenhum arquivo encontrado para processar.")
        return

    # 3. Processamento Interno (A mágica do Pandas acontece aqui)
    caminho_relatorio = processar_relatorio_completo(arquivo_bruto)
    
    if not caminho_relatorio:
        print("Abortando: Falha na geração do relatório consolidado.")
        return

    # 4. Integração Final (API C#)
    print("Preparando envio para a API...")
    if enviar_relatorio_api(caminho_relatorio):
        print("FINALIZADO: Dados processados e enviados com sucesso!")
    else:
        print("AVISO: Relatório gerado localmente, mas não enviado à API.")

if __name__ == "__main__":
    run()