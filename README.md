# Automacao Multifoco - Relatorio de Vendas e Estoque

Este sistema automatiza todo o ciclo de vida dos dados de Vendas e Estoque da Multifoco. A aplicacao realiza a consolidacao dos dados de entrada (arquivos CSV), cruza inteligencias de estoque por lote e EAN, exporta o panorama consolidado em um arquivo Excel (.xlsx) e o envia a uma API externa. Adicionalmente, o sistema possui capacidade nativa de buscar os arquivos transacionais de forma remota via FTP.

## 1. Funcionalidades Principais
- **Processamento Individualizado:** Le planilhas brutas sem cabecalho e aplica regras financeiras e organizacionais de Estoque, Preco de Custo, Validade, Faturamento Atual, entre outras dimensoes.
- **Inteligencia de Data de Entrada:** O sistema descobre a Data de Entrada analisando os lotes do produto no Estoque (indicadores em colunas fixas). Somente credita uma nova data se o montante global de estoque for maior e houver identificacao confirmada de um lote distinto em relacao as execucoes cruzadas anteriores.
- **Captura via FTP Nativa:** O client FTP automatizado sincroniza planilhas (.csv) da rede, hospedadas em servidores do parceiro.
- **Comunicacao Hibrida com API:** O relatorio final formatado e despachado de forma controlada a API governamental e administrativa por meio de endpoints protegidos por autenticacao.
- **Backup e Versionamento:** Todos os arquivos consumidos (`imports/`) sao retidos, carimbados nominalmente com data e hora exata de seu carregamento, e arquivados ordenadamente em fracoes por Mes e Dia.
- **Limpeza de Armazenamento (Retention Policy):** As rotinas mantem sob controle os armazenamentos locais, expurgando backups de meses expirados (com tempo toleravel focado entre 30 a 60 dias) para poupar hardware.

## 2. Arquitetura Fundamental do Projeto

### Estrutura de Diretorios
- **`main.py`**: Motor primario da automacao. Regula a leitura, invoca a sincronizacao FTP, orquestra operacoes Pandas e lida com o repasse informacional pro API.
- **`imports/`**: Pasta base de alocacao bruta. Os arquivos recem formados, manuais ou extraidos via internet, passam por aqui antes do desmembramento.
  - `backups/`: Fichario indexado nos moldes `Mes/Dia`. Preserva arquivos com sua exata data/hora para auditorias peritas em caso de panico do sistema (`VENDA_DD-MM-AAAA_HHhmm.csv`).
- **`output/`**: Diretorio terminal. Onde a automacao hospeda momentaneamente arquivos formatados e limpos (em `xlsx`).
- **`config/`**: Area controladora e global governando Variaveis Fixas de Distribuidor (ID 87), Endpoints, Portas e Enderecos de rede (servindo como passaporte as chaves sigilosas de maquina presentes no ambiente root).
- **`core/`**: Extratores e transformadores analiticos (Pandas):
  - `Col_data_entrada.py`: Regras densas de retro-inteligencias entre tabelas passadas e atuantes.
  - `Col_estoque.py`, `Col_Custo.py`, `Col_data_validade.py`, etc: Isolamento arquitetural para cada processamento fracionado e logica unificada em cada variavel.
- **`utils/`**: Utilitarios transitorios:
  - `api_client.py`: Empacotador de payload de postagem externa de relatorios via tokenbearer.
  - `controler_import.py`: Gerenciamento do arquivamento do historico.
  - `ftp_client.py`: Coleta automatica de nuvem compativel com direcionamentos de portas variaveis.
  - `exporter_excel.py`: Transformador binario (csv -> xlsx) orientador ao layout fisico final requisitado pela diretoria.

## 3. Parametros e Variaveis Globais

Para garantir a harmonia correta das aplicacoes autonomas (comunicadores externos), crie ou altere o seu arquivo isolado (`.env`) contendo suas estipulacoes infraestruturais na base do programa:

```env
API_EMAIL="insira_o_usuario"
API_PASS="insira_a_senha"

BASE_URL="http://url_do_web_service_aqui"

FTP_HOST="endereco_ftp_host"
FTP_PORT=21
FTP_USER="usuario_ftp"
FTP_PASS="senha_ftp"
```

A busca via FTP podera ser preterida ou reacionada mudando comentarios nas diretivas especificas dentro de `main.py`.

## 4. Inicializacao da Automaçao e Utilizacao

Este modelo funciona condicionado a um ambiente blindado e virtual isolado (`.venv`) carregando suas engrenagens vitais (`pandas`, `openpyxl`, `python-dotenv`, `requests`, etc).

**Passo 1:** No bash ou terminal, posicione e de continuidade aos seus processos base habilitando o seu ecossistema.
```bash
source .venv/bin/activate
```

**Passo 2:** Em situacoes onde as planilhas vem de fontes diversas ou a Internet esteja oscilando impossibilitando o FTP, basta inserir seus arquivos `ESTOQUE.csv` e `VENDA.csv` dentro de `imports/`.

**Passo 3:** Conceda inicio ao fluxo orquestrador do sistema.
```bash
python main.py
```

Ira notar informativos semanticos documentando os logs da sua transacao inteira durante o progresso (detecao das tabelas em disco ou downloads provindos do FTP, fatiamento dimensional, cruzamento referencial dos faturamentos e disparo da web-api).# ABS_Multifoco_Automacao
