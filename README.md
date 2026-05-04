# UNR Student Productivity Dashboard
**Author:** Nicole Lacanlale  
**Class:** CS457 Final Project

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
* **Language:** Python3
* **Database:** PostgreSQL
* **Database Adapter:** Psycopg
* **Authentication:** Bcrypt
* **Data Integration:** CSV (External mock course catalog synchronization)
* **Deployment:** Local Deployment

## Installation
1. **Initialize database:** Create a database named `student_dashboard` and run `psql -U your_username -d student_dashboard -f database_dump.sql`
2. **Configure:** Update the credentials in `database.py` to match your local PostgreSQL `user` and `password`.
3. **Dependencies:** Install requirements using `pip install psycopg bcrypt`.
4. **External data:** Ensure mock_unr_catalog.csv is located in the root directory.
5. **Execute:** Run `python3 app.py`.
6. **Test:** Login with the credentials below to access a test user:
    * **Username:** `cs_student`
    * **Password:** `password123`