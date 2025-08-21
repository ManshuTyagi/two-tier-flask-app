# Flask + MySQL Web UI (No Docker)

A minimal two-tier app: Flask backend + MySQL database, with a simple web UI
to add/list/delete items stored in MySQL. **No Docker files included**.

## 1) Requirements
- Python 3.10+
- MySQL 8 (or MariaDB)
- pip

## 2) Setup MySQL
You can use the provided SQL to bootstrap users/tables:
```sql
-- in MySQL shell
SOURCE mysql/init.sql;
```
Or create them manually.

## 3) Configure environment
Copy `.env.example` to `.env` and set your DB credentials:
```bash
cp .env.example .env
# edit .env
```

## 4) Install & run
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Then open: http://localhost:5000/

## 5) API (optional)
- `GET /api/items` — list items
- `POST /api/items` — create item with JSON `{ "name": "..." }`

## Notes
- The app reads DB configuration from env vars: `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`.
- Basic flash messages show feedback on add/delete.
