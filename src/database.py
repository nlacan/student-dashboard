import psycopg

class DatabaseService:

    # Initialize instance connection and cursor
    def __init__(self):
        
        # Open connection
        self.conn = psycopg.connect(
            host="localhost",
            dbname="student_dashboard",
            user="nlacanlale",
            password="phaidei"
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