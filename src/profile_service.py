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