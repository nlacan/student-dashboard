from datetime import datetime, timedelta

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