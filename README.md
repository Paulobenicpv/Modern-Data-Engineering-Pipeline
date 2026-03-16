# Modern Data Engineering Pipeline

Pipeline completo de **Engenharia de Dados** desenvolvido em Python para
demonstrar a construção de um fluxo **ETL (Extract, Transform, Load)**
moderno utilizando boas práticas de Data Engineering.

O projeto simula um cenário real de ingestão de dados provenientes de
uma **API externa**, processamento dos dados e carregamento em uma
camada estruturada para análise.

A arquitetura utiliza ferramentas amplamente usadas em ambientes
corporativos de dados como **Python, Apache Airflow, PostgreSQL e
Docker**, permitindo automação e orquestração de pipelines de dados.

------------------------------------------------------------------------

# Arquitetura do Projeto

O pipeline segue o padrão de arquitetura de dados em camadas:

API → Extract → Raw Data → Transform → Processed Data → Load → Data
Warehouse

Fluxo do pipeline:

1.  **Extract**
    -   Coleta dados de uma API pública
    -   Armazena os dados na camada **Raw**
2.  **Transform**
    -   Limpeza e tratamento dos dados
    -   Seleção de colunas relevantes
    -   Preparação para análise
3.  **Load**
    -   Carregamento do dataset tratado
    -   Preparação para consumo analítico ou carga em banco de dados

------------------------------------------------------------------------

# Estrutura do Projeto

    Modern Data Engineering Pipeline
    │
    ├── dags
    │   └── sales_pipeline.py
    │
    ├── scripts
    │   ├── extract.py
    │   ├── transform.py
    │   └── load.py
    │
    ├── database
    │   └── create_tables.sql
    │
    ├── docker
    │   └── docker-compose.yml
    │
    ├── data
    │   ├── raw
    │   │   └── products.csv
    │   │
    │   ├── processed
    │   │   └── products_clean.csv
    │   │
    │   └── final_products.csv
    │
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

# Tecnologias Utilizadas

-   Python\
-   Pandas\
-   Requests\
-   Apache Airflow\
-   PostgreSQL\
-   Docker\
-   SQLAlchemy

Ferramentas utilizadas para simular pipelines reais de engenharia de
dados utilizados em empresas de tecnologia e analytics.

------------------------------------------------------------------------

# Pipeline ETL

## Extract

Arquivo:

    scripts/extract.py

Responsável por coletar dados de uma API externa.

Fonte de dados:

    https://dummyjson.com/products

Saída gerada:

    data/raw/products.csv

------------------------------------------------------------------------

## Transform

Arquivo:

    scripts/transform.py

Responsável pela transformação dos dados.

Processos realizados:

-   leitura de dados brutos
-   limpeza de dados
-   seleção de colunas
-   preparação para análise

Saída gerada:

    data/processed/products_clean.csv

------------------------------------------------------------------------

## Load

Arquivo:

    scripts/load.py

Responsável por carregar os dados processados.

Saída final:

    data/final_products.csv

------------------------------------------------------------------------

# Como Executar o Projeto

## 1. Clonar o repositório

    git clone https://github.com/Paulobenicpv/Modern-Data-Engineering-Pipeline

Entrar na pasta:

    cd Modern Data Engineering Pipeline

------------------------------------------------------------------------

## 2. Instalar dependências

    pip install -r requirements.txt

------------------------------------------------------------------------

## 3. Executar Pipeline Manualmente

Executar na ordem:

    python scripts/extract.py
    python scripts/transform.py
    python scripts/load.py

Os arquivos serão gerados na pasta:

    data/

------------------------------------------------------------------------

# Orquestração com Airflow

O projeto inclui suporte para **Apache Airflow** para automação do
pipeline.

Arquivo DAG:

    dags/sales_pipeline.py

O Airflow permite:

-   agendamento de pipelines
-   monitoramento de execução
-   controle de falhas
-   dependências entre tarefas

Fluxo do DAG:

Extract → Transform → Load

------------------------------------------------------------------------

# Execução com Docker

O projeto também pode ser executado utilizando Docker.

Executar:

    docker-compose up

Isso inicializa:

-   Airflow
-   PostgreSQL
-   Serviços do pipeline

------------------------------------------------------------------------

# Exemplo de Resultado

  id   title               price   category   stock
  ---- ------------------- ------- ---------- -------
  1    Essence Mascara     9.99    beauty     99
  2    Eyeshadow Palette   19.99   beauty     34
  3    Powder Foundation   14.99   beauty     12

------------------------------------------------------------------------

# Objetivo do Projeto

Este projeto demonstra conhecimentos em:

-   Engenharia de Dados
-   Construção de pipelines ETL
-   Automação de pipelines
-   Manipulação de dados com Python
-   Estruturação de pipelines escaláveis

------------------------------------------------------------------------

# Possíveis Melhorias Futuras

-   Integração com Data Warehouse
-   Arquitetura Bronze / Silver / Gold
-   Monitoramento de pipelines
-   Dashboard Power BI
-   CI/CD para pipelines de dados

------------------------------------------------------------------------

# Autor

Projeto desenvolvido para demonstração prática de Engenharia de Dados e construção de pipelines de dados modernos.
Paulo Beni da Silva Filho - Desenvolvedor
git@github.com:Paulobenicpv/Modern-Data-Engineering-Pipeline.git - Git
https://www.linkedin.com/in/paulo-beni-da-silva-filho-6b3859bb/ - Linkedin

