# Automação Multifoco - Relatório de Vendas e Estoque

Este sistema automatiza todo o ciclo de vida dos dados de Vendas e Estoque da Multifoco. A aplicação realiza a consolidação dos dados de entrada (arquivos CSV), cruza inteligências de estoque por lote e EAN e exporta o panorama consolidado em um arquivo Excel (.xlsx).

## 🚀 1. Funcionalidades Principais
- **Processamento Individualizado:** Lê planilhas brutas sem cabeçalho e aplica regras financeiras e organizacionais de Estoque, Preço de Custo, Validade, Faturamento Atual e etc.
- **Inteligência de Data de Entrada:** O sistema descobre a Data de Entrada analisando os lotes do produto no Estoque (índices `[2]` e `[4]`). Somente credita uma nova data se o valor de estoque for maior e identificar um Lote distinto em relação ao dia anterior cruzado.
- **Backup e Versionamento Automático:** Todos os arquivos consumidos em `imports/` e exportados em `output/` são copiados e arquivados por Mês e Dia.
- **Limpeza Inteligente de Disco (Retention Policy):** As rotinas automatizadas limpam backups de meses anteriores quando atingem o prazo de validade (~30 dias - mantendo o ciclo mensal atual e anterior).


## 📂 2. Arquitetura do Projeto

### Estrutura de Diretórios
- **`main.py`**: Arquivo e motor principal da automação. Orquestra a leitura, manipulação via Pandas e a gestão do armazenamento.
- **`imports/`**: Pasta base inicial. **(Local onde você deve depositar os manuais `ESTOQUE.csv` e `VENDA.csv` antes da execução)**
  - `backups/`: Histórico em formato `Mês/Dia` gerado automaticamente dos arquivos crus importados.
- **`output/`**: Diretório final, onde é disponibilizada a exportação limpa.
  - Guarda os arquivos organizados automaticamente em subpastas `Mês/Dia`, no formato `relatorio_vendas_DD-MM-AA.xlsx`.
- **`core/`**: Inteligência de negócio Pandas, onde moram as lógicas:
  - `Col_data_entrada.py`: Regras avançadas de identificação de lote e EAN baseada nos arquivos antigos do backup histórico.
  - `Col_estoque.py`, `Col_Custo.py`, `Col_data_validade.py`, etc: Extração individual do dataframe de Estoque bruto.
  - `read_Csv.py`: Gestor de leitura sem cabeçalhos.
- **`utils/`**: Ferramentas e serviços de suporte de disco.
  - `controler_import.py`: Gerencia a cópia rotativa pro backup diário dos CSVs em `/imports/backups` e limpeza dos vencidos.
  - `exporter_excel.py`: Gera o Excel final com tipagem organizada e dispara o armazenamento logístico dentro da subpasta em `/output/`.

## ⚙️ 3. Como Inicializar e Rodar

O projeto utiliza um ambiente virtual Python (`.venv`) para concentrar os pacotes de dependências (como `pandas` e `openpyxl`).

**Passo 1:** Garanta que a sua `.venv` esteja ativada no terminal de seu Sistema Linux/Mac.
```bash
source .venv/bin/activate
```

**Passo 2:** Insira os seus arquivos CSV originados do ERP soltos dentro da pasta `imports`.
- `ESTOQUE.csv`
- `VENDA.csv`

**Passo 3:** Rode a automação disparando o script principal.
```bash
python main.py
```

O sistema imprimirá o log em tela anunciando que os CSVs foram detectados, fazendo os backups nas pastas e gerando o seu Excel de exportação!

## 🔄 4. O Fluxo de Operação e Processamento

Quando ativado, o script executa categoricamente os seguintes passos:

1. **Backup da Fonte**: Analisa toda a sujeira contida em `imports/` (arquivos `.csv`), cria as pastas Mês/Data (ex: `03_Marco_2026/10-03-2026`) dentro de `backups/` e arquiva esses originais com segurança.
2. **Coleta de Estruturas Pandas**: Interpreta as colunas de Vendas e do Estoque com agrupamentos, extraindo chaves exclusivas vinculadas por **EAN**.
3. **Cruzamento de Lotes (Data de Entrada)**: 
   - Abre o último arquivo `.xlsx` arquivado dentro do relatórios, para descobrir o "status quo" antes desta nova execução.
   - Abre o penúltimo backup de `ESTOQUE.csv` para traçar a diferença dos lotes.
   - Analisa se o arquivo `ESTOQUE.csv` recém acoplado de hoje teve um realce da quantidade de produtos atrelado à invasão de um Lote diferente.
4. **Exportação Controlada**: Gera o arquivo `relatorio_vendas_XX-XX-XX.xlsx` estruturado na ordem requerida junto a colunas em branco necessárias para uso administrativo futuro.
5. **Automação de Arquivos Excel**: O relatório principal entra na sua correspondente subpasta diária, e em uníssono, as varreduras de pastas mensais limpam lixos vencidos (+30 dias defasados na linha do tempo mensal) descartando excesso de lixo no sistema.