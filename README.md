# Dockerized Airflow Stock Data Pipeline

## Project Overview
This project is a Dockerized data pipeline using **Apache Airflow** that automatically fetches, parses, and stores stock market data into a PostgreSQL database. The pipeline is scheduled to run hourly and includes robust error handling and missing data management.

---

## Features
- Fetches stock market data from a free API (JSON format).
- Parses and extracts relevant data points.
- Updates an existing PostgreSQL table with the extracted data.
- Includes error handling for API failures or missing data.
- Fully Dockerized using Docker Compose for easy deployment.

---

## Prerequisites
- Operating System: Windows / Mac / Linux  
- Docker: >= 24.0  
- Docker Compose: >= 2.18  
- Python: 3.8 (for local testing, optional)

---

## Project Structure
free_stock_pipeline/
├── dags/
│ └── stock_data_dag.py # Airflow DAG definition
├── scripts/
│ └── get_stock_data.py # Python script to fetch and store stock data
├── Dockerfile # Dockerfile for Airflow container
├── docker-compose.yml # Docker Compose configuration
├── requirements.txt # Python dependencies
├── .env # Environment variables (FERNET_KEY, DB credentials)
└── README.md

---

## Installation & Setup

1. Clone the repository** (or download ZIP from GitHub):  
```bash
git clone https://github.com/B-SriiThejaswi/airflow-stock-pipeline.git
cd airflow-stock-pipeline
```

2. Set up environment variables:
- Copy .env.example to .env (if provided).
- Add your database credentials:
POSTGRES_USER=admin
POSTGRES_PASSWORD=admin
POSTGRES_DB=stock_db
FERNET_KEY=<GENERATED_FERNET_KEY>

3. Generate Fernet Key for Airflow:
Airflow requires a FERNET_KEY to encrypt sensitive data (connections, passwords). Generate it using Python:
```bash
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```
- Copy the output and paste it as FERNET_KEY in your .env file.

Docker Compose Usage

1. Build and start the containers:
```bash
docker-compose up --build
```
2. Stop the containers:
```bash
docker-compose down
```
3. Access Airflow UI:
- Open a browser and go to: http://localhost:8080
- Username: admin (created automatically)
- Password: admin

4. Access PostgreSQL DB:
- Host: localhost
- Port: 5432
- Database: stock_db
- User: admin
- Password: admin

Running the Pipeline
- The DAG daily_stock_pipeline is scheduled hourly.
- In the Airflow UI, go to DAGs → daily_stock_pipeline → Graph View.
- Trigger manually if needed.
- The DAG executes the Python script that fetches stock data and updates PostgreSQL.

Notes & Security
- Sensitive information (FERNET_KEY, DB credentials) is managed via .env file.
- Do not commit .env file to public repositories.
- All dependencies are in requirements.txt.
- Ensure Docker and Docker Compose are installed before running.

Versions
- Airflow: 2.8.1
- Python: 3.8
- PostgreSQL: 15+
- Docker: 24+
- Docker Compose: 2.18+

Optional Improvements
- Add more stock symbols or APIs.
- Implement email notifications on failures.
- Extend DAG with multiple tasks for data cleaning and analytics.

References
- https://airflow.apache.org/docs/
- https://www.alphavantage.co/
- https://www.postgresql.org/docs/
