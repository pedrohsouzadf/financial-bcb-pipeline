# Financial BCB Data Pipeline

Pipeline de dados para ingestão, transformação e armazenamento de séries econômicas do Banco Central do Brasil (BCB), utilizando Python, PostgreSQL, MongoDB e Apache Airflow para orquestração.

O projeto demonstra a construção de um pipeline ETL completo, desde a coleta de dados via API até o armazenamento em bancos de dados e orquestração de tarefas.

---

# Arquitetura do Pipeline

O fluxo de dados segue o modelo ETL:

API Banco Central → Extract → Transform → Load → Orquestração Airflow

```
            +---------------------+
            |  BCB API (SGS)      |
            +----------+----------+
                       |
                       v
                Extract (Python)
                       |
                       v
               Transform (Pandas)
                       |
        +--------------+--------------+
        |                             |
        v                             v
  PostgreSQL (SQL)            MongoDB (NoSQL)
        |                             |
        +-------------+---------------+
                      |
                      v
                 Apache Airflow
               (Orquestração DAG)
```

---

# Tecnologias Utilizadas

- Python
- Pandas
- Requests
- PostgreSQL
- MongoDB
- SQLAlchemy
- Psycopg2
- Apache Airflow
- Docker
- Jupyter Lab

---

# Fonte de Dados

Os dados são coletados da API pública do Banco Central do Brasil:

https://api.bcb.gov.br/dados/serie/bcdata.sgs

Séries utilizadas neste projeto:

| Série | Código BCB |
|------|------|
| SELIC | 11 |
| IPCA | 433 |

---

# Estrutura do Projeto

```
financial-bcb-pipeline

├── dags
│   └── bcb_pipeline_dag.py
│
├── src
│   ├── extract.py
│   ├── transform.py
│   ├── load_sql.py
│   └── load_mongo.py
│
├── requirements.txt
├── docker-compose.yml
└── README.md
```

---

# Descrição dos Módulos

## extract.py

Responsável pela extração dos dados da API do Banco Central.

Principais etapas:

- chamada HTTP para API
- conversão da resposta JSON para DataFrame
- padronização inicial das colunas

---

## transform.py

Responsável pela limpeza e transformação dos dados utilizando Pandas.

Principais transformações:

- conversão de datas
- conversão de valores para numérico
- remoção de registros nulos
- remoção de duplicados

---

## load_sql.py

Responsável pela carga dos dados no banco PostgreSQL utilizando SQLAlchemy.

Fluxo:

1. conexão com banco via variáveis de ambiente
2. criação automática da tabela (caso não exista)
3. inserção dos dados utilizando `to_sql`

---

## load_mongo.py

Responsável pela carga dos dados no MongoDB.

Fluxo:

1. conexão com MongoDB via URI
2. conversão do DataFrame para lista de documentos
3. inserção dos registros na coleção

---

## bcb_pipeline_dag.py

Define o DAG do Airflow responsável pela orquestração do pipeline.

---

# Orquestração com Airflow

O pipeline é executado através de um DAG com as seguintes tarefas:

```
extract_task >> transform_task >> [load_sql_task, load_mongo_task]
```

Etapas do pipeline:

### Extract
Coleta dados da API do Banco Central.

### Transform
Realiza limpeza e padronização dos dados.

### Load SQL
Armazena os dados estruturados no PostgreSQL.

### Load Mongo
Armazena os dados no MongoDB em formato de documentos.

---

# Executando o Projeto

## 1. Clonar o repositório

```
git clone https://github.com/seu-usuario/financial-bcb-pipeline.git
cd financial-bcb-pipeline
```

---

## 2. Criar ambiente virtual

```
python3 -m venv .venv
source .venv/bin/activate
```

---

## 3. Instalar dependências

```
pip install -r requirements.txt
```

---

## 4. Configurar variáveis de ambiente

Criar arquivo `.env`:

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=financial_db

MONGO_URI=mongodb://localhost:27017
MONGO_DB=financial_data
MONGO_COLLECTION=bcb_series
```

---

## 5. Executar pipeline manualmente

```
python src/run_pipeline.py
```

---

## 6. Executar via Airflow

Testar o DAG:

```
airflow dags test bcb_financial_pipeline 2024-12-31
```

---

# Exemplo de Dados

Após transformação os dados possuem a estrutura:

| data | valor | serie |
|-----|------|------|
| 2024-01-01 | 11.75 | selic |
| 2024-02-01 | 11.75 | selic |
| 2024-03-01 | 11.25 | selic |
| 2024-01-01 | 0.42 | ipca |

---

# Objetivo do Projeto

Este projeto foi desenvolvido para demonstrar habilidades em:

- Engenharia de dados
- Construção de pipelines ETL
- Integração com APIs
- Manipulação de dados com Pandas
- Orquestração de pipelines com Airflow
- Integração com bancos SQL e NoSQL

---

# Possíveis Melhorias Futuras

- ingestão incremental de dados
- versionamento de dados
- monitoramento de pipelines
- alertas de falha
- deploy em ambiente cloud
- armazenamento em Data Lake
- criação de dashboard analítico

---

# Autor

Pedro Henrique

Projeto desenvolvido para estudo e portfólio em Engenharia de Dados e Ciência de Dados.
