# Smart Watch Monitoring API

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)

Laboratory work #5 for the Databases course.

A REST API built with Flask and MySQL for a smart watch monitoring database (`smartwatch_db`). It provides CRUD endpoints for all entities, `1:1`, `1:M` and `M:M` relationships, and MySQL stored programs: stored procedures, a user-defined function, a cursor with dynamic SQL, and triggers.

## Tech Stack

- Python, Flask 3.0
- Flask-SQLAlchemy 3.1 (ORM)
- MySQL + `mysql-connector-python` 8.2
- PyYAML (configuration)

## Project Structure

Request flow: `Route (Blueprint) → Controller → Service → DAO → Domain (SQLAlchemy model)`.

```text
smart_watch/
├── app.py                      # Entry point: DB config, Blueprint registration, db.create_all()
├── lab5_stored_programs.sql    # Stored procedures, UDF, cursor and triggers
├── requirements.txt
└── app/
    ├── __init__.py             # SQLAlchemy instance (db)
    ├── config/
    │   └── app.yml.example     # Config template (copy to app.yml)
    └── my_project/auth/
        ├── domain/             # ORM models (14 tables)
        ├── dao/                # Database access, stored procedure calls
        ├── service/            # Business logic, conversion to DTO
        ├── controller/         # HTTP handling, status codes, rollback on errors
        └── route/              # Flask Blueprints
```

## Database Schema

```mermaid
erDiagram
    USERS ||--o{ WATCHES : "owner_id"
    USERS ||--o{ WATCHES : "wearer_id"
    ADDRESSES ||--o{ WATCHES : "home_address_id"
    WATCH_MODELS ||--o{ WATCHES : "model_id"
    WATCH_MODELS ||--o{ WATCH_MODEL_FEATURES : "model_id"
    FEATURES ||--o{ WATCH_MODEL_FEATURES : "feature_id"

    WATCHES ||--|| WATCH_HARDWARE_SETTINGS : "1:1 (watch_id)"
    WATCHES ||--o{ EMERGENCY_CONTACTS : "watch_id"
    WATCHES ||--o{ ALERT_HISTORY : "watch_id"
    ALERT_TYPES ||--o{ ALERT_HISTORY : "alert_type_id"
    WATCHES ||--o{ HEART_RATE_LOGS : "watch_id"
    WATCHES ||--o{ LOCATION_LOGS : "watch_id"
    WATCHES ||--o{ BATTERY_LOGS : "watch_id"
    WATCHES ||..o{ WATCH_NOTES : "no FK, enforced by triggers"
```

The 14 tables above are created by SQLAlchemy (`db.create_all()`). The `deleted_addresses_log` audit table is created by `lab5_stored_programs.sql`.

## MySQL Stored Programs

All of these are defined in [`lab5_stored_programs.sql`](lab5_stored_programs.sql).

### Trigger-based integrity for `watch_notes`

`watch_notes` references `watches` without a physical `FOREIGN KEY`. Integrity is enforced by triggers:

- `trg_watch_notes_before_insert`: rejects a note with a non-existent `watch_id`.
- `trg_watch_notes_before_update`: rejects changing `watch_id` to a non-existent watch.
- `trg_watches_before_delete_notes`: blocks deleting a watch that still has notes.

### Stored procedures and function

| Name | Description |
|---|---|
| `sp_insert_feature(name, description)` | Parameterized insert into `features` |
| `sp_link_model_and_feature(brand, model_name, feature_name)` | Links a model and a feature (`M:M`) by their names instead of IDs |
| `sp_insert_10_noname_features()` | Inserts 10 rows named `Noname<N>`, continuing from the highest existing number |
| `fn_avg_alert_criticality()` | UDF that returns the average `criticality_level` from `alert_types` |
| `sp_get_avg_alert_criticality()` | Calls the UDF in a `SELECT` |
| `sp_split_features_randomly()` | Uses a cursor and dynamic SQL to create two timestamped tables (`features_part1_<ts>`, `features_part2_<ts>`) and randomly splits all `features` rows between them |

### Other triggers

- `trg_watches_no_double_zero`, `trg_watches_no_double_zero_update`: a watch `serial_number` cannot end with `00`.
- `trg_forbid_delete_alert_history`: rows in `alert_history` cannot be deleted.
- `trg_log_address_delete`: deleted addresses are copied into `deleted_addresses_log` with a timestamp.

## Getting Started

### 1. Clone and install dependencies

```bash
git clone https://github.com/Red-dDog/flask_DB_example_lab5.git
cd flask_DB_example_lab5

python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Create the database

```sql
CREATE DATABASE IF NOT EXISTS smartwatch_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Configure the connection

Copy the template and put your MySQL credentials in it:

```bash
# Windows (PowerShell)
Copy-Item app/config/app.yml.example app/config/app.yml
# Linux / macOS
cp app/config/app.yml.example app/config/app.yml
```

`app/config/app.yml` is in `.gitignore`, so your password stays local.

### 4. Run the app (creates the tables)

Run from the project root, because the config path is relative:

```bash
python app.py
```

On startup, `db.create_all()` creates the tables. The API runs at `http://127.0.0.1:5000`.

### 5. Load the stored programs

The triggers need the tables from step 4 to exist. In a second terminal (the server can keep running), from the project root:

```bash
mysql -u root -p --default-character-set=utf8mb4 smartwatch_db -e "source lab5_stored_programs.sql"
```

This command works in PowerShell, cmd and bash. `--default-character-set=utf8mb4` is needed because the trigger error messages are in Ukrainian. You can also open and run the script in MySQL Workbench.

## API Reference

Base URL: `http://127.0.0.1:5000`

### CRUD endpoints

Each resource supports:

| Method | Path | Success | Errors |
|---|---|---|---|
| `GET` | `/<resource>` | `200` list | — |
| `GET` | `/<resource>/<id>` | `200` object | `404 {"message": "... not found"}` |
| `POST` | `/<resource>` | `201` created object | `400 {"error": "..."}` |
| `PUT` | `/<resource>/<id>` | `200` updated object | `404`, `400` |
| `DELETE` | `/<resource>/<id>` | `204 No Content` | `404`, `400` |

Database errors, including trigger errors, are returned as `400 {"error": "..."}`.

| Resource | Notes |
|---|---|
| `/users` | |
| `/addresses` | `GET /addresses/<id>/watches` returns watches at the address. Deletions are logged by a trigger |
| `/watch_models` | `GET /watch_models/<id>/features` returns the model's features (`M:M`) |
| `/features` | |
| `/watches` | `serial_number` cannot end with `00`. A watch with notes cannot be deleted |
| `/watch_notes` | `watch_id` is validated by triggers |
| `/alert_types` | |
| `/alerts` | `alert_history` table. `DELETE` is always rejected by a trigger |
| `/emergency_contacts` | |
| `/watch_hardware_settings` | The ID is `watch_id` (`1:1` with `watches`) |
| `/heart_rate_logs` | |
| `/location_logs` | |
| `/battery_logs` | |

### Stored procedure endpoints

| Method | Path | Calls | Body |
|---|---|---|---|
| `POST` | `/procedures/insert-feature` | `sp_insert_feature` | `{"feature_name": "...", "description": "..."}` |
| `POST` | `/procedures/link-model-feature` | `sp_link_model_and_feature` | `{"brand": "...", "model_name": "...", "feature_name": "..."}` |
| `POST` | `/procedures/insert-10-noname` | `sp_insert_10_noname_features` | — |
| `GET` | `/procedures/avg-criticality` | `sp_get_avg_alert_criticality` | — |
| `POST` | `/procedures/split-features` | `sp_split_features_randomly` | — |

## Example Scenario

The database starts empty, so create the related records first. The IDs below assume a fresh database. Otherwise, use the `id` values returned by the `POST` requests.

The examples use `curl` with bash syntax (Linux, macOS, Git Bash). For PowerShell, see [below](#powershell).

```bash
# 1. Create a user, an address and a watch model (each gets id = 1)
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" \
  -d '{"first_name": "John", "last_name": "Doe", "phone": "+380501234567", "email": "john@example.com"}'

curl -X POST http://127.0.0.1:5000/addresses -H "Content-Type: application/json" \
  -d '{"city": "Lviv", "street": "Shevchenka", "building": "10"}'

curl -X POST http://127.0.0.1:5000/watch_models -H "Content-Type: application/json" \
  -d '{"brand": "Garmin", "model_name": "Fenix 7"}'

# 2. Add a feature through a stored procedure and link it to the model by name
curl -X POST http://127.0.0.1:5000/procedures/insert-feature -H "Content-Type: application/json" \
  -d '{"feature_name": "GPS", "description": "Built-in GPS tracker"}'

curl -X POST http://127.0.0.1:5000/procedures/link-model-feature -H "Content-Type: application/json" \
  -d '{"brand": "Garmin", "model_name": "Fenix 7", "feature_name": "GPS"}'

curl http://127.0.0.1:5000/watch_models/1/features

# 3. Create a watch (201), then check that the trigger rejects a serial number ending with 00 (400)
curl -X POST http://127.0.0.1:5000/watches -H "Content-Type: application/json" \
  -d '{"serial_number": "SN-12345", "model_id": 1, "owner_id": 1, "wearer_id": 1, "home_address_id": 1}'

curl -X POST http://127.0.0.1:5000/watches -H "Content-Type: application/json" \
  -d '{"serial_number": "SN-12300", "model_id": 1, "owner_id": 1, "wearer_id": 1}'

# 4. Other procedures
curl -X POST http://127.0.0.1:5000/procedures/insert-10-noname
curl http://127.0.0.1:5000/procedures/avg-criticality
curl -X POST http://127.0.0.1:5000/procedures/split-features
```

### PowerShell

In PowerShell, `curl` is an alias for `Invoke-WebRequest`. Use `Invoke-RestMethod` instead:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/watch_models `
  -ContentType "application/json" `
  -Body '{"brand": "Garmin", "model_name": "Fenix 7"}'

Invoke-RestMethod http://127.0.0.1:5000/procedures/avg-criticality
```

## Author

[Red-dDog](https://github.com/Red-dDog)
