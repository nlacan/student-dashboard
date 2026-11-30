import psycopg
import os

# Database connections and queries
class DatabaseService:
    def __init__(self):
        
        # Open connection using environment variables instead of hardcoded values
        self.conn = psycopg.connect(
            host= os.environ.get("DB_HOST", "localhost"),
            dbname= os.environ.get("DB_NAME", "student_dashboard"),
            user= os.environ.get("DB_USER"),
            password= os.environ.get("DB_PASSWORD")
        )

        # Make cursor
        self.cur = self.conn.cursor()

    # Fetch a row
    def fetch_row(self, query, params=None):
        self.cur.execute(query, params or ())
        return self.cur.fetchone()
    
    # Fetch all rows
    def fetch_all(self, query, params=None):
        self.cur.execute(query, params or ())
        return self.cur.fetchall()
    
    # Insert, update, or delete rows
    def write(self, query, params=None):
        try:
            self.cur.execute(query, params or ())
            self.conn.commit()

        except Exception as e:
            self.conn.rollback()
            raise e

    # Close the connection and cursor
    def close(self):
        self.cur.close()
        self.conn.close()