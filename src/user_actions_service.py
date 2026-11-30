import csv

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