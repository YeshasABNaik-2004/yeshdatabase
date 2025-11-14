# Ecommerce Analytics Sandbox

Mini ecommerce dataset with ingestion + analytics query ready for demos and interviews.

## Skills Demonstrated
- CSV generation and validation
- SQLite schema design and idempotent ingestion
- SQL joins and aggregate reporting
- Python scripting for data engineering
- Data modeling for ecommerce workflows
- Git-friendly project organisation

## Quick Demo (GIF Placeholder)
*Drop an animated GIF of the `python ingest.py` + `sqlite3 ecom.db ".read query.sql"` workflow here once you record it.*

## How to Run
1. Create and activate a virtual environment (recommended):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2. (No external packages required; the standard library is enough.)
3. Load the data into SQLite:
   ```powershell
   python ingest.py
   ```
4. Inspect the latest 25 orders:
   ```powershell
   sqlite3 ecom.db ".read query.sql"
   ```

### One-Command Automation
After activating your environment, run everything (ingest + query output) with:
```powershell
python run_pipeline.py
```
The script loads all CSVs, executes `query.sql`, and prints the results in a table.

## Example Query Results
| order_id | order_date | customer_name  | customer_email             | computed_total | recorded_total | payment_status | payment_method | product_names                                                   | num_items |
|----------|------------|----------------|----------------------------|----------------|----------------|----------------|----------------|-----------------------------------------------------------------|-----------|
| 1040     | 2025-09-20 | Tara Wilson    | tara.wilson@example.com    | 335.0          | 335.0          | completed      | upi            | External Hard Drive 2TB,Bluetooth Speaker,Smartphone Gimbal     | 3         |
| 1039     | 2025-09-12 | Samuel Green   | samuel.green@example.com   | 508.0          | 508.0          | failed         | cod            | Graphic Drawing Tablet,Smartwatch Pro,Fitness Tracker Band      | 3         |
| 1038     | 2025-09-05 | Riya Sen       | riya.sen@example.com       | 495.0          | 495.0          | refunded       | card           | Adjustable Laptop Stand,Portable SSD 1TB,Ergonomic Gaming Chair | 3         |

## What to Talk About in Interviews
- Architected an idempotent ingestion pipeline with referential integrity across five tables.
- Balanced realistic ecommerce scenarios (refunds, COD failures, pending payments) to showcase edge-case handling.
- Authored a complex SQL report blending aggregations, concatenations, and windowing-by-date logic.
- Documented runnable steps and storytelling aids to accelerate onboarding, demos, and code reviews.
