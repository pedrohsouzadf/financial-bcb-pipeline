# Financial BCB Data Pipeline

Pipeline de dados ETL que ingere séries econômicas públicas do Banco Central do Brasil (SELIC, IPCA), transforma os dados e os carrega em bancos SQL e NoSQL, com orquestração via Apache Airflow.

## Objetivo

Demonstrar, na prática, as etapas de um pipeline de engenharia de dados: extração via API, transformação com Pandas, carga em dois modelos de banco distintos e orquestração de tarefas — habilidades centrais para as áreas de Analytics Engineering e Data/Cloud Engineering.

## Arquitetura

```
API Banco Central (SGS) -> Extract (Python) -> Transform (Pandas) -> Load (PostgreSQL / MongoDB) -> Orquestração (Airflow)
```

## Stack

Python / Pandas / SQLAlchemy / Psycopg2 / PostgreSQL / MongoDB / Apache Airflow / Docker / Jupyter Lab

## Como executar

Passo 1: `git clone` e criação de ambiente virtual (`python3 -m venv .venv`)
Passo 2: `pip install -r requirements.txt`
Passo 3: Configurar `.env` com as credenciais de PostgreSQL e MongoDB
Passo 4: Rodar manualmente com `python src/run_pipeline.py` ou via Airflow (`airflow dags test bcb_financial_pipeline <data>`)

## Estrutura

```
dags/               (DAG do Airflow)
src/extract.py       (Coleta via API do BCB)
src/transform.py     (Limpeza e padronização com Pandas)
src/load_sql.py      (Carga no PostgreSQL)
src/load_mongo.py    (Carga no MongoDB)
docker-compose.yml
requirements.txt
```

## Roadmap (próximos passos)

• Deploy em ambiente cloud (AWS): substituir o Airflow local por MWAA ou orquestrar via Step Functions/Lambda
• Armazenamento bruto em S3 (data lake) antes da carga estruturada
• Ingestão incremental e monitoramento de falhas
• Dashboard analítico consumindo os dados carregados (Power BI)

## Sobre este projeto

Desenvolvido para estudo e portfólio em Engenharia de Dados, como parte da minha transição para uma carreira de BI/Dados + Cloud Computing (AWS). Atualmente estudando para o AWS Certified Solutions Architect – Associate (SAA-C03) e AWS Certified Data Engineer – Associate (DEA-C01).

**Autor:** Pedro Henrique
