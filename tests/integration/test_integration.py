# Integration tests using a real postgres database (running via docker) instead of mocks,
# since they test actual sql behavior that mocking cannot verify

import os
from datetime import date
from dotenv import load_dotenv

from database import DatabaseService
from auth_service import Authenticator
from profile_service import ProfileService
from dashboard_service import DashboardService
from user_actions_service import UserActionsService

# load .env so DatabaseService can read DB_HOST/DB_NAME/DB_USER/DB_PASSWORD,
load_dotenv()

#============test case 1: register then login============

# registering a new user should let that same user immediately log in
# with the password they registered with
def test_register_then_login():
    db = DatabaseService()    # real connection to the docker postgres container
    auth = Authenticator(db)

    username = "integration_test_user1"

    try:
        # register a brand new test user
        register_success, register_message = auth.registerUser(username, "test_password123")
        assert register_success is True
        assert register_message == "Account created successfully!"

        # log in immediately with the same credentials
        login_success, login_message = auth.loginUser(username, "test_password123")
        assert login_success is True
        assert login_message == "Login successful!"

    finally:
        # delete the test user so this test can run again later
        # without a "username already taken" conflict
        db.write("DELETE FROM Student WHERE username = %s", (username,))
        db.close()

#============test case 2: complete profile and check its complete============

# a new user should start with an incomplete profile, and after
# filling it out, is_profile_complete and get_profile should show the correct, completed data
def test_complete_profile_then_check():
    db = DatabaseService()
    auth = Authenticator(db)
    profile = ProfileService(db)

    username = "integration_test_user2"

    try:
        auth.registerUser(username, "test_password123")

        # profile should be incomplete right after registering (no profile data yet)
        assert profile.is_profile_complete(username) is False

        # fill out the profile
        profile.complete_profile(username, "0123456789", "test", "user", "2000-01-01", "CSE")

        # now it should be complete
        assert profile.is_profile_complete(username) is True

        # get_profile should return the correct data we just inserted
        row = profile.get_profile(username)
        assert row == (username, 123456789, "test", "user", date(2000, 1, 1), "CSE")

    finally: # cleanup
        db.write("DELETE FROM Student WHERE username = %s", (username,))
        db.close()

#============test case 3: add assignments with correct priority ordering============

# adding assignments with mixed priority levels in a deliberately scrambled
# order should come back from get_top_tasks sorted HIGH -> MEDIUM -> LOW,
# since the ORDER BY CASE logic is real sql we can't verify with a mock
def test_add_assignment_then_check_ordering():
    db = DatabaseService()
    auth = Authenticator(db)
    actions = UserActionsService(db)
    dashboard = DashboardService(db)

    username = "integration_test_user3"
    course_id = "TEST101"
    today = date.today()

    try:
        # create the student (assignment.username has a foreign key to Student)
        auth.registerUser(username, "test_password123")

        # create a course directly (assignment.course_id has a foreign key to Course)
        # need to this because the sync_external_catalog() method is not part of this test
        db.write("INSERT INTO Course (course_id, course_name) VALUES (%s, %s)", (course_id, "Test Course"))

        # add 3 assignments, intentionally not in priority order
        actions.add_assignment(username, course_id, "low_task", "desc", "homework", today, "LOW")
        actions.add_assignment(username, course_id, "high_task", "desc", "homework", today, "HIGH")
        actions.add_assignment(username, course_id, "medium_task", "desc", "homework", today, "MEDIUM")

        top_tasks = dashboard.get_top_tasks(username)

        # should come back re-ordered as high, medium, low
        assert top_tasks[0][1] == "high_task"
        assert top_tasks[1][1] == "medium_task"
        assert top_tasks[2][1] == "low_task"

    finally: # cleanup
        db.write("DELETE FROM Assignment WHERE username = %s", (username,))
        db.write("DELETE FROM Student WHERE username = %s", (username,))
        db.write("DELETE FROM Course WHERE course_id = %s", (course_id,))
        db.close()

#============test case 4: log habit progress twice to show accumulation============

# logging progress for the same habit twice on the same day should add up
def test_log_habit_progress_twice_accumulates():
    db = DatabaseService()
    auth = Authenticator(db)
    actions = UserActionsService(db)

    username = "integration_test_user4"

    try:
        auth.registerUser(username, "test_password123")
        actions.add_habit(username, "drink water", 8)

        # log progress twice today
        actions.log_habit_progress(username, "drink water", 3)
        actions.log_habit_progress(username, "drink water", 2)

        # check the stored value from the db directly
        result = db.fetch_row(
            "SELECT progress_counter FROM HabitLog WHERE username = %s AND habit_name = %s AND logged = CURRENT_DATE",
            (username, "drink water")
        )

        # should be 5 now
        assert result[0] == 5

    finally: # cleanup
        db.write("DELETE FROM HabitLog WHERE username = %s", (username,))
        db.write("DELETE FROM Habit WHERE username = %s", (username,))
        db.write("DELETE FROM Student WHERE username = %s", (username,))
        db.close()

#============test case 5: sync catalog, then get courses============

# syncing the mock unr catalog csv should actually insert real course rows,
# which get_all_unr_courses should then be able to read back
def test_sync_catalog_then_get_courses():
    db = DatabaseService()
    actions = UserActionsService(db)

    try:
        # reads mock_unr_catalog.csv
        actions.sync_external_catalog()

        courses = actions.get_all_unr_courses()

        # should have at least one real course now
        assert len(courses) > 0

    finally: # cleanup
        db.close()