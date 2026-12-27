# Retail Data Engineering Project | Azure Databricks

## 📌 Project Overview

This project demonstrates an end-to-end Retail Data Engineering solution built using **Azure Databricks, PySpark, and Spark SQL**.

The objective is to integrate data from multiple sources, build scalable ETL pipelines, transform raw data into business-ready datasets, and enable business users to explore retail insights using Databricks AI/BI Genie.

The project follows the **Medallion Architecture (Bronze, Silver, and Gold)** and uses Delta Lake, Unity Catalog, Databricks Declarative Pipelines, and Databricks Jobs to build and orchestrate the complete data processing workflow.

## 🏗️ Project Architecture

The following diagrams illustrate the overall data engineering architecture, including multi-source ingestion, Medallion Architecture, data transformation, governance, orchestration, and analytics.

### 1. End-to-End Data Engineering Architecture

<p align="center">
  <img src="./architecture/retail_data_architecture.png"
       alt="Retail Data Engineering Architecture"
       width="60%"
       height="60%">
</p>

## 🛠️ Technologies Used

| Technology                       | Purpose                               |
| -------------------------------- | ------------------------------------- |
| Azure Databricks                 | Data engineering platform             |
| PySpark                          | Data ingestion and transformation     |
| Spark SQL                        | Data querying and transformations     |
| Delta Lake                       | Reliable data storage                 |
| Databricks Auto Loader           | Incremental file ingestion            |
| Unity Catalog                    | Data governance and access management |
| Databricks Declarative Pipelines | Managed data transformation pipelines |
| Databricks Jobs                  | Pipeline orchestration                |
| Metric Views                     | Semantic layer and business metrics   |
| Databricks AI/BI Genie           | Natural language analytics            |
| PostgreSQL                       | Relational data source                |
| Salesforce                       | CRM data source                       |
| Azure Blob Storage               | File-based data source                |

## 📂 Data Sources

The project integrates data from three different sources:

**1. PostgreSQL**

- Relational database tables.
- Product and inventory-related data.

**2. Salesforce**

- CRM data.
- Account and opportunity information.

**3. Azure Blob Storage**

- File-based transaction data.
- Ingested using Databricks Auto Loader through Unity Catalog Volumes.

## 🔄 Data Engineering Workflow

### 1. Data Ingestion – Bronze Layer

- Integrated data from PostgreSQL, Salesforce, and Azure Blob Storage.
- Used Databricks Auto Loader for incremental file ingestion from Blob Storage.
- Used Unity Catalog Volumes to access source files.
- Built ingestion pipelines to load data into Bronze tables.
- Stored ingested data in Delta format.

### 2. Data Cleaning and Transformation – Silver Layer

- Cleaned and transformed data using PySpark and Spark SQL.
- Handled null values, duplicates, and data quality issues.
- Applied business transformation logic.
- Standardized datasets across different source systems.
- Maintained clean and validated Delta tables.

### 3. Business Transformation – Gold Layer

- Created business-ready datasets for analytics.
- Implemented fact and dimension tables using Star Schema modelling.
- Enriched sales data by combining relevant datasets.
- Prepared analytical datasets for business reporting and insights.

## ⚙️ Pipeline Development and Orchestration

- Developed ETL pipelines using PySpark and Spark SQL.
- Implemented Databricks Declarative Pipelines for managed transformations.
- Created schema views to organize and expose datasets.
- Orchestrated end-to-end pipelines using Databricks Jobs.
- Configured task dependencies and execution workflows.
- Monitored pipeline runs and validated successful execution.

## 🔐 Data Governance – Unity Catalog

Used Unity Catalog to organize and manage the data platform.

- Managed catalogs, schemas, tables, and volumes.
- Organized data across different layers.
- Managed data access and governance.
- Supported centralized data management.

## 📊 Semantic Layer – Metric Views

Created Metric Views to define business metrics and relationships on top of Gold layer datasets.

- Defined reusable business metrics.
- Established relationships between analytical datasets.
- Organized business-level measures for reporting.
- Provided a semantic foundation for Databricks Genie.

## 🤖 AI-Powered Analytics – Databricks Genie

Created a Databricks AI/BI Genie agent specifically for the retail project.

- Configured Genie to understand retail business datasets.
- Connected the semantic layer and Gold layer data.
- Enabled natural language interaction with retail data.
- Allowed business users to ask questions without writing SQL queries.
- Made analytical insights more accessible to business teams.

## 🥉 Medallion Architecture

| Layer  | Description                                             |
| ------ | ------------------------------------------------------- |
| Bronze | Raw data ingested from multiple source systems.         |
| Silver | Cleaned, validated, and transformed data.               |
| Gold   | Business-ready datasets with fact and dimension tables. |

## 🎯 Key Learning Outcomes

- Building end-to-end data engineering pipelines.
- Integrating data from multiple source systems.
- Implementing incremental ingestion using Auto Loader.
- Working with PySpark and Spark SQL.
- Implementing Medallion Architecture using Delta Lake.
- Developing declarative data pipelines.
- Applying Star Schema dimensional modelling.
- Managing data using Unity Catalog.
- Orchestrating workflows using Databricks Jobs.
- Creating semantic Metric Views.
- Building AI-powered analytics using Databricks Genie.

## 🚀 Project Outcome

Successfully developed an end-to-end retail data engineering platform that integrates multiple data sources, processes data through Bronze, Silver, and Gold layers, and delivers business-ready datasets for analytics.

The project combines modern data engineering practices with AI-powered analytics to make retail data more accessible and useful for business decision-making.

## 🙏 Acknowledgement

I referred to the **DataBeli YouTube channel** for learning and guidance throughout the development of this project.

The project was implemented hands-on to gain practical experience with Azure Databricks, PySpark, Spark SQL, and modern end-to-end data engineering concepts.

---

**Built with Azure Databricks | PySpark | Spark SQL | Delta Lake | Unity Catalog**
