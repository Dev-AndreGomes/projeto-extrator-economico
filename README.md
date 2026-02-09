# 🚀 Projeto de Engenharia de Dados: Extrator Econômico

![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📌 Sobre o Projeto
Este repositório contém o núcleo de um pipeline de dados (ETL). O objetivo é automatizar a extração de indicadores econômicos via Java, garantir a persistência em um ambiente conteinerizado com Docker e realizar o refinamento técnico dos dados utilizando Python.

## 🏗️ Arquitetura do Pipeline

O fluxo de dados segue as seguintes etapas:

1. **Extração (Java/Spring Boot):** Consome dados de APIs externas e persiste os dados brutos na tabela `indicadores`.
2. **Infraestrutura (Docker/PostgreSQL):** Banco de dados relacional isolado em container para garantir a portabilidade do ambiente.
3. **Tratamento (Python/Pandas):** Processo de ETL responsável por ler os dados brutos, tratar duplicatas, converter tipos e gerar a tabela refinada `economia_limpa`.


## 🚀 Como Executar
1. **Clonar o Repositório**
    ```Bash
    git clone [https://github.com/Dev-AndreGomes/projeto-extrator-economico.git](https://github.com/Dev-AndreGomes/projeto-extrator-economico.git)


2. **Subir o Banco de Dados** (Docker)
Na raiz do projeto, execute:
    ```Bash
    docker-compose up -d


3. **Rodar o Extrator** (Java)
Execute via IDE ou terminal:

    ```Bash
    cd extrator-economico
    mvn spring-boot:run

    
4. **Rodar o Script de Limpeza** (Python)
Instale as bibliotecas necessárias e execute o processamento:

    ```Bash
    pip install pandas sqlalchemy psycopg2-binary
    python scripts-python/limpeza_dados.py

    
**Desenvolvido por André Gomes**
