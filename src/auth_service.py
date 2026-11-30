import bcrypt
import psycopg

# User authentication
class Authenticator:
    def __init__(self, db):
        self.db = db

        # Register query
        self.registerQuery = """
            INSERT INTO Student (username, password_hash)
            VALUES (%s, %s)
        """

        # Login query
        self.loginQuery = """
            SELECT username, password_hash
            FROM Student
            WHERE username = %s
        """

    # Register user
    def registerUser(self, username, password):
        hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        try:
            self.db.write(self.registerQuery, (username, hashed_pw.decode()))
            return True, "Account created successfully!"
        except psycopg.errors.UniqueViolation:
            return False, "Username already taken."

    # Login user
    def loginUser(self, username, password):
        user = self.db.fetch_row(self.loginQuery, (username,))

        # User not in database
        if not user:
            return False, "User not found."

        stored_hash = user[1].encode()

        if not bcrypt.checkpw(password.encode(), stored_hash):
            return False, "Incorrect password."
        
        return True, "Login successful!"