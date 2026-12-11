# Wiremit Graduate Trainee - Engineering Practical

## Project Overview

A simple monet transfer service built with Python, FastAPI and PostgreSQL. It allows customers to create, view and cancel transfers.

## Technology Used

* Python 3.12
* FastAPI
* uvicorn
* PostgreSQL
* Psycopg
* Pytest
* Docker and Docker Compose
* Github Actions

## Transfer Rules

* Minimum transfer amount between 10.00 and 1000.00
* Transfer fee: 3% of the amount, with a minimum fee of 2.00
* New transfers are saved with "PENDING" status
* Only pending transfers can be cancelled

## Project Structure

- `app/main.py` – FastAPI endpoints.
- `app/database.py` – PostgreSQL connection.
- `app/fee.py` – Transfer fee calculation.
- `database/schema.sql` – Database tables and constraints.
- `database/seed.sql` – Sample data.
- `database/queries.sql` – Required SQL queries.
- `tests/` – Automated tests.
- `Dockerfile` – API container configuration.
- `docker-compose.yml` – API and PostgreSQL services.
- `.github/workflows/ci.yml` – Automated testing with GitHub Actions.

## Running the Project

### 1. Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Update the database password in `.env`. Do not commit this file

### 2. Start the application

Make sure Docker Desktop is running, then execute:

```bash
docker compose up --build -d
```

The API and PostgreSQL will start in containers

### 3. Access the API

Open the interactive API documentation:

http://localhost:8000/docs

Check the database connection:

`GET /health`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API and database availability |
| POST | `/transfers` | Create a transfer |
| GET | `/transfers/{transfer_id}` | Retrieve a transfer |
| PATCH | `/transfers/{transfer_id}/cancel` | Cancel a pending transfer |
| GET | `/customers/{customer_id}/transfers` | List a customer's transfers |

The customer transfers endpoint supports an optional status filter, for example:

`/customers/1/transfers?status=PENDING`

## Database Queries

The SQL queries are located in `database/queries.sql`:

1. Find pending transfers older than one hour.
2. Calculate monthly transfer totals and fees per customer.
3. Find customers who have not made any transfers.

**Assumption:** The monthly totals query includes all transfer statuses because the practical brief does not specify a status filter.

## Automated Testing

Run the tests locally:

```bash
python -m pytest -v
```

The project uses pytest to test fee calculations and API behaviour. Selected API tests use mocked database connections to isolate endpoint behaviour and allow testing in GitHub Actions without requiring a live PostgreSQL database.

The application has also been tested against PostgreSQL using Docker Compose.

## Continuous Integration

GitHub Actions automatically runs the automated tests when changes are pushed to, or a pull request targets, the `main` branch.