# BharatBricks @ IITM — Databricks Free Edition Workshop

A hands-on, beginner-friendly workshop that walks participants end-to-end on the Databricks Lakehouse:
ingest raw files, build tables and views, create an AI/BI dashboard, spin up a Genie space, build a tiny
AI agent, and wrap it all in a Databricks App.

Everything here runs on **Databricks Free Edition** with **Serverless** compute.

## What you will build

| Folder | What it produces |
|---|---|
| `01_data_ingestion_and_transformation/` | Delta tables (`customers`, `products`, `orders`, `transactions`, `users`, `emissions`) and a few analytics views. |
| `02_aibi_dashboard/`                    | An AI/BI dashboard with KPIs, payment-method breakdown, product revenue, monthly sales and more. |
| `03_genie/`                             | A curated Genie space with instructions, certified joins and benchmark questions. |
| `04_agent/`                             | A simple LangGraph-based AI agent that can query the transactions table. |
| `05_application/`                       | A Databricks App (Streamlit) that embeds the dashboard. |

## Prerequisites

- A Databricks **Free Edition** account (sign up at https://www.databricks.com/learn/free-edition).
- Permission to **create a catalog** on the metastore. Free Edition grants this by default; the setup notebook will create a catalog called `bricksiitm` with schema `bbiitm`.
- **Serverless** compute enabled (default on Free Edition).

## Run order

Run the notebooks in this exact order. Each notebook has a "How to run" section at the top and ends with
a "Next step" pointer.

1. `01_data_ingestion_and_transformation/00_setup_catalog_schema_volume` — creates catalog + schema + Volume **and auto-copies all files from `raw_data/` into the Volume**.
2. `01_data_ingestion_and_transformation/01_ingest_customers_products_orders`
3. `01_data_ingestion_and_transformation/02_ingest_transactions`
4. `01_data_ingestion_and_transformation/03_ingest_users_and_emissions`
5. `01_data_ingestion_and_transformation/04_create_gold_views`
6. `02_aibi_dashboard/01_create_dashboard` — run cells, then follow the UI walkthrough to create the dashboard.
7. `03_genie/01_create_genie_space` — run cells, then follow the UI walkthrough to create the Genie space.
8. `04_agent/01_simple_agent` — install libs, run cells, chat with the agent.
9. `05_application/00_deploy_app` — paste your dashboard embed URL into `app.yaml`, deploy the app.

## How to load this repo into Databricks

The easiest path is **Git folders**:

1. In Databricks click **Workspace → Repos → Add Repo**.
2. Point it at this GitHub repo (or upload a zip of the project).
3. Open the folders from inside the workspace and run notebooks directly.

Alternatively, upload notebooks one by one via **File → Import → Upload**.

## Data overview

All source files live in `raw_data/`:

| File | Rows | Notes |
|---|---|---|
| `customerscsv.csv` / `customersjson.json` | 5 | 5 named customers (Alice, Ben, Carla, David, Emma). |
| `productscsv.csv` / `productsjson.json`   | 4 | Simple catalog. |
| `orderscsv.csv`   / `ordersjson.json`     | 5 | Orders placed by the 5 named customers. |
| `transactions_2025_01_*.csv`              | 50 × 4 | Four weekly files of store transactions — messy product names, multiple payment methods and store locations. This is the **primary** dataset for the dashboard, Genie, and agent. |
| `users_dirty.csv`                         | 50 | Users with signup dates in multiple formats — we clean them during ingestion. |
| `Emissions_Data_2023.csv`                 | ~3,100 | Wide county-level emissions reference data; we only keep a small subset. |

## Instructor tips

- Encourage participants to run cells **one at a time** (Shift + Enter). Free Edition responds quickly, and stepping through helps them see what each cell does.
- Each notebook ends with a "Next step" pointer — use that to keep the room in sync.
- The Genie notebook is where workshop participants usually get the biggest "wow"; budget 20+ minutes for it.
- Agent notebook installs pip packages and restarts the Python kernel — warn the class before running.

## Troubleshooting

| Problem | Fix |
|---|---|
| `TABLE_OR_VIEW_NOT_FOUND` | You skipped an ingestion step — re-run notebook 01 → 04. |
| Volume upload fails | Ensure you created the Volume (notebook `00_setup_catalog_schema_volume`). |
| Agent notebook errors on import | Make sure you ran the `%pip install` cell and the `%restart_python` line. |
| Dashboard iframe is blank in the app | Confirm the dashboard is **Published** (not draft) and `DASHBOARD_URL` points to the `/embed/` URL. |
