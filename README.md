# Retail Data Engineering Project | Azure Databricks

## Project Overview

An end-to-end Retail Data Engineering project built using **Azure Databricks, PySpark, and Spark SQL**.

The project integrates data from multiple sources, processes data through the Medallion Architecture, and transforms raw data into business-ready datasets. It also includes pipeline orchestration, data governance, semantic metric views, and AI-powered analytics using Databricks Genie.

## Project Architecture

The architecture illustrates the complete data flow, from source ingestion to data transformation and business analytics.

### 1. End-to-End Data Engineering Architecture

<p align="center">
  <img src="./architecture/retail_data_architecture.png"
       alt="Retail Data Engineering Architecture"
       width="60%"
       height="60%">
</p>

### 2. End-to-End Workflow Execution

<p align="center">
  <img src="./architecture/retail_job_Workflow.gif"
       alt="Retail Data Engineering Job Workflow"
       width="80%">
</p>

## Technologies Used

- **Platform:** Azure Databricks
- **Programming:** Python, PySpark, Spark SQL
- **Storage:** Delta Lake, Azure Blob Storage
- **Data Ingestion:** Databricks Auto Loader, Unity Catalog Volumes
- **Pipeline Development:** Databricks Declarative Pipelines
- **Orchestration:** Databricks Jobs
- **Governance:** Unity Catalog
- **Analytics:** Metric Views, Databricks AI/BI Genie
- **Source Systems:** PostgreSQL, Salesforce

## Data Engineering Workflow

### 1. Bronze Layer – Data Ingestion

Integrated data from multiple source systems:

- **PostgreSQL:** Relational database ingestion.
- **Salesforce:** CRM data ingestion.
- **Azure Blob Storage:** File ingestion using Databricks Auto Loader and Unity Catalog Volumes.

Raw data is ingested and stored in Delta tables.

### 2. Silver Layer – Data Cleaning and Transformation

- Cleaned and transformed data using PySpark and Spark SQL.
- Handled null values, duplicate records, and data quality issues.
- Standardized data from different source systems.
- Stored validated datasets in Delta tables.

### 3. Gold Layer – Business Transformation

- Created business-ready datasets.
- Built fact and dimension tables using Star Schema modelling.
- Enriched datasets by combining relevant source data.
- Prepared analytical tables for reporting and business insights.

## Pipeline Development and Orchestration

- Developed ETL pipelines using PySpark and Spark SQL.
- Implemented Databricks Declarative Pipelines for data transformations.
- Created schema views to organize and expose datasets.
- Orchestrated end-to-end workflows using Databricks Jobs and task dependencies.

## Data Governance – Unity Catalog

- Organized data using catalogs and schemas.
- Managed tables and volumes.
- Used centralized data governance and access management.

## Semantic Layer – Metric Views

- Created Metric Views on Gold layer datasets.
- Defined reusable business metrics and dataset relationships.
- Prepared a semantic layer for analytical queries.

## AI-Powered Analytics – Databricks Genie

- Created a Databricks AI/BI Genie agent for the retail project.
- Connected business datasets and semantic metric views.
- Enabled business users to explore retail data using natural language queries.

## Project Outcome

Developed an end-to-end retail data platform that integrates multiple source systems, processes data through Bronze, Silver, and Gold layers, and provides business-ready datasets for analytics through Databricks Genie.

## Acknowledgement

Referred to the **DataBeli YouTube channel** for learning and guidance during project development. The project was implemented hands-on to gain practical experience with Azure Databricks and modern data engineering concepts.

---

**Core Technologies:** Azure Databricks | Python | PySpark | Spark SQL | Delta Lake | Unity Catalog | PostgreSQL | Salesforce
