import bcrypt
import psycopg
from datetime import datetime, timedelta
import csv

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
    
    # Check if profile complete
    def is_profile_complete(self, username):
        row = self.db.fetch_row("""
            SELECT student_id, first_name, last_name, birthdate, program_name
            FROM Student
            WHERE username = %s
        """, (username,))

        if not row:
            return False

        return all(row)


# Weekly summary dashboard
class DashboardService:
    def __init__(self, db):
        self.db = db

    # Current week helper
    def get_current_week_range(self):
        now = datetime.now()
        monday = now - timedelta(days=now.weekday())
        start_of_week = monday.replace(hour=0, minute=0, second=0, microsecond=0)
        sunday = start_of_week + timedelta(days=6)
        end_of_week = sunday.replace(hour=23, minute=59, second=59, microsecond=999999)
        return start_of_week, end_of_week

    # Return Student's enrollments
    def get_student_courses(self, username):
        query = """
            SELECT course_id
            FROM StudentCourse
            WHERE username = %s
            ORDER BY course_id
        """
        return self.db.fetch_all(query, (username,))

    # Return number of unfinished assignments
    def get_unfinished_assignments_count(self, username):
        start, end = self.get_current_week_range()
        query = """
            SELECT COUNT(*)
            FROM Assignment
            WHERE username = %s
            AND status = 'unfinished'
            AND due_date BETWEEN %s AND %s
        """
        result = self.db.fetch_row(query, (username, start, end))
        return result[0]

    # Return number of upcoming assessments
    def get_upcoming_assessments_count(self, username):
        start, end = self.get_current_week_range()
        query = """
            SELECT COUNT(*)
            FROM Assessment
            WHERE username = %s
            AND assessment_date BETWEEN %s AND %s
        """
        result = self.db.fetch_row(query, (username, start, end))
        return result[0]

    # Return top 5 uncompleted tasks
    def get_top_tasks(self, username, limit=5):
        start, end = self.get_current_week_range()
        query = """
            SELECT course_id, assignment_name, finish_priority_level, due_date
            FROM Assignment
            WHERE username = %s
            AND status = 'unfinished'
            AND due_date BETWEEN %s AND %s
            ORDER BY 
                CASE finish_priority_level
                    WHEN 'HIGH' THEN 1
                    WHEN 'MEDIUM' THEN 2
                    WHEN 'LOW' THEN 3
                    ELSE 4
                END,
                due_date ASC
            LIMIT %s
        """
        return self.db.fetch_all(query, (username, start, end, limit))

    # Return 5 habits in progress
    def get_habits_in_progress(self, username, limit=5):
        start, end = self.get_current_week_range()
        query = """
            SELECT 
                h.habit_name,
                h.goal,
                COALESCE(SUM(l.progress_counter), 0) AS progress,
                ROUND(
                    COALESCE(SUM(l.progress_counter), 0)::numeric / NULLIF(h.goal, 0),
                    2
                ) AS completion_ratio
            FROM Habit h
            LEFT JOIN HabitLog l
                ON h.username = l.username
                AND h.habit_name = l.habit_name
                AND l.logged BETWEEN %s AND %s
            WHERE h.username = %s
            GROUP BY h.habit_name, h.goal
            ORDER BY completion_ratio DESC NULLS LAST
            LIMIT %s
        """
        return self.db.fetch_all(query, (start, end, username, limit))

    # Return total study hours for the current week
    def get_total_study_hours(self, username):
        start, end = self.get_current_week_range()
        query = """
            SELECT COALESCE(
                SUM(EXTRACT(EPOCH FROM (session_end - session_start)) / 3600),
                0
            )
            FROM StudySession
            WHERE username = %s
            AND session_start BETWEEN %s AND %s
        """
        result = self.db.fetch_row(query, (username, start, end))
        return round(result[0], 2)

    # Return most productive day of the current week
    def get_most_productive_day(self, username):
        start, end = self.get_current_week_range()
        query = """
            SELECT 
                TO_CHAR(session_start, 'Day') AS day_name,
                SUM(EXTRACT(EPOCH FROM (session_end - session_start))) AS total_seconds
            FROM StudySession
            WHERE username = %s
            AND session_start BETWEEN %s AND %s
            GROUP BY day_name
            ORDER BY total_seconds DESC
            LIMIT 1
        """
        result = self.db.fetch_row(query, (username, start, end))
        return result[0] if result else None

    # Return percentage of tasks that are high priority
    def get_high_priority_tasks_percentage(self, username):
        start, end = self.get_current_week_range()
        query = """
            SELECT
                COUNT(*) FILTER (WHERE finish_priority_level = 'HIGH') AS high_count,
                COUNT(*) AS total
            FROM Assignment
            WHERE username = %s
            AND due_date BETWEEN %s AND %s
        """
        high, total = self.db.fetch_row(query, (username, start, end))
        if total == 0:
            return 0
        return round((high / total) * 100, 2)
    
# User actions (managing assignments, assesssments, habits, study sessions)
class UserActionsService:
    def __init__(self, db):
        self.db = db

    # Return all assignments
    def get_assignments(self, username):
        return self.db.fetch_all("SELECT * FROM Assignment WHERE username = %s", (username,))

    # Add to assignments
    def add_assignment(self, username, course_id, name, desc, a_type, due, priority):
        query = """
            INSERT INTO Assignment (username, course_id, assignment_name, description, 
                assignment_type, due_date, finish_priority_level, status)
            VALUES (%s, %s, %s, %s, %s, %s, %s, 'unfinished')
        """
        self.db.write(query, (username, course_id, name, desc, a_type, due, priority))

    # Delete from assignments
    def delete_assignment(self, username, course_id, name):
        query = "DELETE FROM Assignment WHERE username = %s AND course_id = %s AND assignment_name = %s"
        self.db.write(query, (username, course_id, name))

    # Mark an assignment as completed
    def update_assignment_status(self, username, course_id, name, new_status):
        query = "UPDATE Assignment SET status = %s WHERE username = %s AND course_id = %s AND assignment_name = %s"
        self.db.write(query, (new_status, username, course_id, name))

    # Return all assessments
    def get_assessments(self, username):
        return self.db.fetch_all("SELECT * FROM Assessment WHERE username = %s", (username,))

    # Add to assessments
    def add_assessment(self, username, course_id, name, desc, a_type, date, priority):
        query = """
            INSERT INTO Assessment (username, course_id, assessment_name, description, 
                assessment_type, assessment_date, study_priority_level)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        self.db.write(query, (username, course_id, name, desc, a_type, date, priority))

    # Return all habits
    def get_habits(self, username):
        return self.db.fetch_all("SELECT * FROM Habit WHERE username = %s", (username,))

    # Add to habits
    def add_habit(self, username, name, goal):
        query = "INSERT INTO Habit (username, habit_name, goal, created) VALUES (%s, %s, %s, CURRENT_DATE)"
        self.db.write(query, (username, name, goal))

    # Delete a habit
    def delete_habit(self, username, name):
        self.db.write("DELETE FROM Habit WHERE username = %s AND habit_name = %s", (username, name))

    # Log a habit
    def log_habit_progress(self, username, name, progress):
        query = """
            INSERT INTO HabitLog (username, habit_name, logged, progress_counter)
            VALUES (%s, %s, CURRENT_DATE, %s)
            ON CONFLICT (username, habit_name, logged) 
            DO UPDATE SET progress_counter = HabitLog.progress_counter + EXCLUDED.progress_counter
        """
        self.db.write(query, (username, name, progress))

    # Return all study sessions
    def get_study_logs(self, username):
        return self.db.fetch_all("SELECT * FROM StudySession WHERE username = %s", (username,))

    # Log a study session
    def add_study_log(self, username, course_id, start, end):
        query = "INSERT INTO StudySession (username, course_id, session_start, session_end) VALUES (%s, %s, %s, %s)"
        self.db.write(query, (username, course_id, start, end))

    # Delete a log
    def delete_study_log(self, username, session_start):
        query = "DELETE FROM StudySession WHERE username = %s AND session_start = %s"
        self.db.write(query, (username, session_start))

    # Get all available courses
    def get_all_unr_courses(self):
        return self.db.fetch_all("SELECT course_id, course_name, professor FROM Course ORDER BY course_id")

    # Get student's courses
    def track_course(self, username, course_id):
        query = "INSERT INTO StudentCourse (username, course_id) VALUES (%s, %s)"
        self.db.write(query, (username, course_id))

    # Remove course
    def untrack_course(self, username, course_id):
        query = "DELETE FROM StudentCourse WHERE username = %s AND course_id = %s"
        self.db.write(query, (username, course_id))

    # Sync mock UNR catalog
    def sync_external_catalog(self):
            with open('mock_unr_catalog.csv', mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    query = """
                        INSERT INTO Course (course_id, course_name, professor, room, days, start_time, end_time)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                        ON CONFLICT (course_id) DO UPDATE SET
                            course_name = EXCLUDED.course_name,
                            professor = EXCLUDED.professor,
                            room = EXCLUDED.room,
                            days = EXCLUDED.days,
                            start_time = EXCLUDED.start_time,
                            end_time = EXCLUDED.end_time
                    """
                    params = (
                        row['course_id'], row['course_name'], row['professor'],
                        row['room'], row['days'], row['start_time'], row['end_time']
                    )
                    self.db.write(query, params)