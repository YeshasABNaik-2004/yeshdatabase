# Presentation Notes

## Talking Points
- Curated five interlinked CSVs to mirror a mid-sized ecommerce workflow.
- Enforced SQLite foreign keys and idempotent inserts via `INSERT OR REPLACE`.
- Captured real-world payment edge cases (pending, failed, refunded) for richer analytics.
- Complex SQL query surfaces computed totals, payment health, and product mix per order.
- Python ingestion script converts column types safely and prints verification counts.
- Dataset stays within the last 12 months for timely reporting demos.
- Documentation includes GIF placeholder, interview angles, and reproducible commands.

## Elevator Pitch
“This project is a self-contained ecommerce analytics sandbox: five high-quality CSVs feed a SQLite database through an idempotent Python loader, and a single SQL report surfaces customer, payment, and product insights for the latest orders. It’s perfect for demos, interviews, or onboarding because you can ingest, query, and tell a story about data quality, modeling decisions, and analytics value in minutes.”

## Suggested Commit Messages
- `feat: add realistic ecommerce CSV datasets`
- `feat: ingest sqlite loader with idempotent inserts`
- `feat: add latest-orders analytics query and docs`

## Next Steps / Extensions
- Add pytest-powered data validation checks (record counts, totals, FK coverage).
- Expose the dataset via a lightweight FastAPI or Streamlit dashboard.
- Layer in cohort and CLV metrics to extend interview talking points.
- Automate ingestion + query execution with a GitHub Actions workflow.
