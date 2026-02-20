# Automação Multifoco - ETL e Integração API

## 1. Visão Geral
Este sistema automatiza o ciclo de vida de dados de vendas e estoque da Multifoco. A aplicação realiza a extração de dados brutos de um servidor FTP, executa transformações complexas via Pandas e integra os resultados consolidados em uma API C# (ASP.NET Core) operando em ambiente de containers Docker.

## 2. Arquitetura do Projeto
O software foi desenvolvido seguindo o princípio de separação de responsabilidades para garantir modularidade e manutenibilidade.

### Estrutura de Pastas
* **main.py**: Ponto de entrada e orquestrador do fluxo principal.
* **core/**: Contém a inteligência de negócio e módulos de processamento.
    * **processor.py**: Orquestrador de cálculos e união de dataframes (Vendas, Estoque, Custo, Faturamento, Validade).
    * **capturer.py**: Gestor de identificação de arquivos locais e limpeza automática.
    * **transformer.py**: Módulo de limpeza inicial e normalização de dados brutos.
* **utils/**: Ferramentas de suporte e integração.
    * **api_client.py**: Cliente HTTP para comunicação e upload de arquivos para a API C#.
    * **ftp_client.py**: Cliente para coleta de arquivos via protocolo FTP.
    * **storage_manager.py**: Lógica de retenção e limpeza de diretórios (limite de 3 arquivos).
* **config/**: Configurações globais e gestão de ambiente.
    * **settings.py**: Centralização de variáveis do .env e gestão de constantes do sistema.

## 3. Fluxo de Operação
O processo segue rigorosamente as seguintes etapas:
1. **Sincronização**: Download da planilha mais recente do servidor FTP para o diretório de entrada.
2. **Saneamento**: Gerenciamento da pasta de entrada, mantendo apenas os arquivos mais recentes para controle de armazenamento.
3. **Processamento ETL**: Execução de módulos específicos para cálculo de estoque, faturamento total por EAN, custos e datas de entrada/validade.
4. **Consolidação**: Merge encadeado dos dados processados utilizando a chave primária "Código EAN".
5. **Integração**: Autenticação e envio do relatório finalizado para a API via requisição multipart/form-data através de sessão persistente.

## 4. Configuração do Ambiente
O sistema utiliza um arquivo **.env** para gestão de credenciais e endereços:
* **BASE_URL**: URL base da API.
* **API_EMAIL / API_PASS**: Credenciais de autenticação para acesso aos endpoints protegidos.
* **FTP_HOST / FTP_USER / FTP_PASS**: Dados de conexão para o servidor de arquivos.

## 5. Notas de Desenvolvimento
* **Segurança**: O cliente de API utiliza persistência de sessão (requests.Session) para gerenciar cookies de autenticação de forma automática.
* **Retenção de Dados**: Implementada lógica de expurgo automático para evitar o preenchimento excessivo de disco nos diretórios de importação e exportação.

---