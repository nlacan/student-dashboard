# CS457 Final Project
# Author: Nicole Lacanlale

# UNR STUDENT PRODUCTIVITY DASHBOARD
# The student productivity dashboard is a centralized tracking system
# that allows users to manage and view academic activities along with 
# productivity statistics. Students can track their assignments, any 
# assessments (quizzes, exams, midterms, finals), courses they are registered 
# in, personal habits they want to implement, and study/deep focus sessions. 
# Students will also be able to create a personal account where they can 
# securely access their own information.

# TO DO 
# [ ] DashboardService
# [ ] CLIService
# [ ] UserActionsService (probably need to break this down)
# [ ] Add external data (finals schedule, academic calendar dates, Reno weather API)
# [ ] Separate classes into files then an app.py
# [ ] Polish CLI with rich and pyfiglet
# [ ] Add comments
# [ ] README Documentation
# [ ] Demo
# [ ] Submission materials (pg dumps, etc)

import psycopg
from psycopg import errors
import bcrypt
import os
import subprocess

# Postgres operations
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
        self.cur.execute(query, params or ())
        self.conn.commit()

    # Close the connection and cursor
    def close(self):
        self.cur.close()
        self.conn.close()


# Authentication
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

        # user not in database
        if not user:
            return False, "User not found."

        stored_hash = user[1].encode()

        if not bcrypt.checkpw(password.encode(), stored_hash):
            return False, "Incorrect password."
        
        return True, "Login successful!"
        
# Profile completion and getting profile
class ProfileService:
    def __init__(self, db):
        self.db = db
    
        # Complete profile query
        self.completeProfileQuery = """
            UPDATE Student
            SET student_id = %s,
                first_name = %s,
                last_name = %s,
                birthdate = %s,
                program_name = %s
            WHERE username = %s
        """

        # Update profile query
        self.getProfileQuery = """
            SELECT username, student_id, first_name, last_name, birthdate, program_name
            FROM Student
            WHERE username = %s
        """

    # Complete profile
    def complete_profile(self, username, student_id, first, last, birthdate, program_name):
        self.db.write(
            self.completeProfileQuery,
            (student_id, first, last, birthdate, program_name, username)
        )

    # Get profile
    def get_profile(self, username):
        return self.db.fetch_row(self.getProfileQuery, (username,))


# Weekly summary dashboard
class DashboardService:

    # Initialize instance database
    def __init__(self, db):
        self.db = db

    # Get weekly assignments ordered by priority

    # Get weekly assessments ordered by priority

    # Get weekly course progress per course (assignments)

    # Get weekly active habits

    # Get weekly completed habits

    # Get weekly study hours

    # Get weekly study hours per course

    # Get most productive day of the week

    # Get program insights

    # Get school wide insights

    # Build dashboard (not sure if I want to keep this)

# CLI (use input, output)
class CLIService:
    def __init__(self, auth_service, dashboard_service, profile_service):
        self.auth = auth_service
        self.dashboard = dashboard_service
        self.profile = profile_service
        self.current_user = None

    def run(self):
        running = True
        print("\nWelcome to the UNR Productivity Dashboard!\n")
        print("===============================================\n")

        while running:
            choice = self.show_auth_menu()

            if choice == "1":
                success = self.handle_login()

                if success:
                    self.clear_screen()
                    self.dashboard_loop()

            elif choice == "2":
                self.handle_register()

            elif choice == "3":
                self.clear_screen()
                print("\nExiting app...")
                running = False

            else:
                self.clear_screen()
                print("\nInvalid option. Please try again.\n")

    def show_auth_menu(self):
        print("Select an option:")
        print("[1] Create a new account")
        print("[2] Login to existing account")
        print("[3] Exit app\n")

        return input("> ")

    def handle_login(self):
        pass

    def handle_register(self):
        pass

    def clear_screen(self):
        subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

    def show_dashboard(self):
        pass

    def view_assignments(self):
        pass

    def view_assessments(self):
        pass

    def view_habits(self):
        pass

    def view_stats(self):
        pass

    def logout(self):
        pass

# User actions
# class UserService:

def main():
    cli = CLIService(None, None, None)
    cli.run()

if __name__ == "__main__":
    main()