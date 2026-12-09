# UNR Student Productivity Dashboard
**Author:** Nicole Lacanlale  
**Class:** CS457 Final Project (Program), CS333 (Tests + CI/CD Pipeline)

## Overview
The UNR Student Productivity Dashboard is a centralized tracking system designed to help students manage academic activities and
personal habits. It allows users to track their courses, manage assignments and assessments, log study sessions, and maintain habits within a single integrated environment.

## Features
* **Personalized Dashboard:** View real-time productivity metrics, including total weekly study hours, percentage of tasks that are high priority, and your most productive day of the week.
* **Academic Management:** Track assignments and assessments with specific priority levels (High/Medium/Low) and completion statuses.
* **Course Integration:** Sync with the UNR Course Catalog via an external data import and manage your semester schedule (uses a mock UNR Course Catalog contained within a CSV for simplicity)
* **Habit Tracking:** Define personal goals (e.g., "Drink 8 glasses of water" or "Read for 30 minutes") and log daily progress with automated completion ratios.
* **Study Logging:** Record study sessions for specific courses.

## Tech Stack
* **Language:** Python 3
* **Database:** PostgreSQL
* **Database Adapter:** Psycopg
* **Authentication:** Bcrypt
* **Data Integration:** CSV (External mock course catalog synchronization)
* **Testing:** Pytest (unit + integration), pytest-cov for coverage
* **CI/CD:** GitHub Actions (automated testing on every push/PR, automated release builds via PyInstaller)
* **Deployment:** Local deployment, or download a prebuilt standalone executable from Releases

## Installation

### Option A: Docker
1. Make sure Docker is installed and running.
2. Create a `.env` file in the project root:
```
DB_HOST=localhost
DB_NAME=student_dashboard
DB_USER=your_username
DB_PASSWORD=your_password
```
3. Run `docker-compose up -d`. This starts Postgres and automatically loads `sql/schema_dump.sql`.
4. Install dependencies: `pip install -r requirements.txt`
5. Run the app: `python3 src/app.py`

### Option B: Manual Postgres setup
1. Create a database named `student_dashboard`.
2. Load the schema: `psql -U your_username -d student_dashboard -f sql/schema_dump.sql`
3. Create a `.env` file as shown above with your actual Postgres credentials.
4. Install dependencies: `pip install -r requirements.txt`
5. Ensure `mock_unr_catalog.csv` is located in the project root.
6. Run the app: `python3 src/app.py`

### Option C: Prebuilt executable
Download the latest release `.zip` from the Releases page. It includes the standalone executable, `schema_dump.sql`, and `mock_unr_catalog.csv`. Set up a `.env` as above, run the schema against your Postgres instance, then run the included executable.

## Testing

* **Unit tests** can be run standalone. They mock the database layer entirely, so no Postgres instance is needed to run them.
* **Integration tests** hit a real Postgres database, so a live Postgres instance has to be running first. This project uses Docker to create a Postgres instance. Use `docker-compose up -d`, then run the integration tests with `pytest tests/integration`
* **Full suite with coverage** (requires Postgres running in Docker, same as above): Run `pytest tests/unit tests/integration --cov=src --cov-report=term-missing`


## CI/CD
* **CI** runs automatically on every push/PR to `main`: spins up a Postgres service container, loads the schema, and runs the full test suite with coverage reporting.
* **CD** runs automatically after a successful CI run on `main`: builds a standalone executable with PyInstaller and publishes it as a GitHub Release, bundled together with the schema and mock catalog CSV.