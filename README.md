# Institutional Trade Ledger API

A financial transaction ledger built with **Python (Flask)** and **PostgreSQL**. Designed to demonstrate immutable data recording patterns used in institutional finance.

## 🚀 Key Features
* **Immutable Ledger:** Transactions are append-only to ensure a complete audit trail.
* **Type Safety:** 100% type-checked using `mypy` strict mode.
* **Precision:** Uses `Decimal` for all monetary values to avoid floating-point errors.
* **Infrastructure:** PostgreSQL database running in Docker.

## 🛠 Tech Stack
* **Language:** Python 3.11+
* **Framework:** Flask
* **Database:** PostgreSQL
* **Tools:** Docker, mypy, psycopg2

## ⚙️ How to Run
1. Start the database:
   ```bash
   docker run --name fintech-db -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres