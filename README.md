# Free Stock Pipeline

This project runs a free, Dockerized Airflow pipeline to fetch stock data and store it in PostgreSQL.

## Setup

1. Ensure Docker is installed.
2. Clone or download the project.
3. Navigate to project root in terminal.
4. Run:

```bash
docker-compose up --build
```

5. Open Airflow UI: http://localhost:8080
6. Trigger DAG: `daily_stock_pipeline`
7. Check PostgreSQL for updated stock data.
