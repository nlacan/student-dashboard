# Unit tests for DashboardService class

from datetime import datetime, timedelta

from dashboard_service import DashboardService
from unittest.mock import MagicMock

#============test cases for get_current_week_range method============

# get_current_week_range should return a start and end datetime object
# self.db not actually used in this method, but we still need to pass a mock db to the constructor
def test_get_current_week_range_properties():
    mock_db = MagicMock()    # mock database (unused here, but constructor needs it)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get the current week's range
    start, end = service.get_current_week_range()

    # start should be a monday (weekday() == 0) at exactly midnight
    assert start.weekday() == 0
    assert start.hour == 0
    assert start.minute == 0
    assert start.second == 0
    assert start.microsecond == 0

    # end should be a sunday (weekday() == 6) at the last possible microsecond
    assert end.weekday() == 6
    assert end.hour == 23
    assert end.minute == 59
    assert end.second == 59
    assert end.microsecond == 999999

    # end should be exactly 6 days after start (monday -> sunday)
    assert (end.date() - start.date()).days == 6

#============test cases for get_student_courses method============

# courses exist, should return them
def test_get_student_courses_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list of course_id tuples
    mock_db.fetch_all.return_value = [("CS302",), ("CS301",)]

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get courses for test_user
    result = service.get_student_courses("test_user")

    # assert that the result matches the mocked data
    assert result == [("CS302",), ("CS301",)]

# no courses, should return an empty list (not crash)
def test_get_student_courses_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no tracked courses
    mock_db.fetch_all.return_value = []

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get courses for a user tracking none
    result = service.get_student_courses("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for get_unfinished_assignments_count method============

# some unfinished assignments exist, should return the count
def test_get_unfinished_assignments_count_returns_count():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with the count (this is what
    # SELECT COUNT(*) always returns, which is a single-value row, never None)
    mock_db.fetch_row.return_value = (3,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get unfinished assignment count for test_user
    result = service.get_unfinished_assignments_count("test_user")

    # assert that the result matches the mocked count
    assert result == 3

# no unfinished assignments, count should be 0 (COUNT(*) never returns None)
def test_get_unfinished_assignments_count_zero():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with 0, simulating no unfinished assignments
    mock_db.fetch_row.return_value = (0,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get unfinished assignment count for a user with none
    result = service.get_unfinished_assignments_count("test_user")

    # assert that the result is 0
    assert result == 0

#============test cases for get_upcoming_assessments_count method============

# some upcoming assessments exist, should return the count
def test_get_upcoming_assessments_count_returns_count():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with the count
    mock_db.fetch_row.return_value = (2,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get upcoming assessment count for test_user
    result = service.get_upcoming_assessments_count("test_user")

    # assert that the result matches the mocked count
    assert result == 2

# no upcoming assessments, count should be 0
def test_get_upcoming_assessments_count_zero():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with 0
    mock_db.fetch_row.return_value = (0,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get upcoming assessment count for a user with none
    result = service.get_upcoming_assessments_count("test_user")

    # assert that the result is 0
    assert result == 0

#============test cases for get_top_tasks method============

# unfinished tasks exist, should return them in whatever order the query gave
def test_get_top_tasks_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list of task tuples
    mock_db.fetch_all.return_value = [("CS302", "hw1", "HIGH", "2026-12-01")]

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get top tasks for test_user
    result = service.get_top_tasks("test_user")

    # assert that the result matches the mocked data
    assert result == [("CS302", "hw1", "HIGH", "2026-12-01")]

# no unfinished tasks, should return an empty list (not crash)
def test_get_top_tasks_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list
    mock_db.fetch_all.return_value = []

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get top tasks for a user with none
    result = service.get_top_tasks("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for get_habits_in_progress method============

# habits with progress exist, should return them (ratio math happens in postgres, not python)
def test_get_habits_in_progress_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list of habit progress tuples
    mock_db.fetch_all.return_value = [("drink water", 8, 4, 0.5)]

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get habits in progress for test_user
    result = service.get_habits_in_progress("test_user")

    # assert that the result matches the mocked data
    assert result == [("drink water", 8, 4, 0.5)]

# no habits, should return an empty list (not crash)
def test_get_habits_in_progress_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list
    mock_db.fetch_all.return_value = []

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get habits in progress for a user with none
    result = service.get_habits_in_progress("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for get_total_study_hours method============

# study sessions exist, result should be rounded to 2 decimal places
def test_get_total_study_hours_rounds_correctly():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a raw (unrounded) hour value
    mock_db.fetch_row.return_value = (5.6789,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get total study hours for test_user
    result = service.get_total_study_hours("test_user")

    # assert that the result is rounded to 2 decimal places
    assert result == 5.68

# no study sessions, SQL's COALESCE(..., 0) means we get 0, never None, should not crash
def test_get_total_study_hours_zero():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return 0, simulating no study sessions this week
    mock_db.fetch_row.return_value = (0,)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get total study hours for a user with no study sessions
    result = service.get_total_study_hours("test_user")

    # assert that the result is 0 (rounded, still 0)
    assert result == 0

#============test cases for get_most_productive_day method============

# study sessions exist this week, should return the day name with the most total time
def test_get_most_productive_day_returns_day():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with the day name and total seconds
    mock_db.fetch_row.return_value = ("Monday   ", 7200)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get most productive day for test_user
    result = service.get_most_productive_day("test_user")

    # assert that the result is the day name (first element of the tuple)
    assert result == "Monday   "

# no study sessions at all this week, fetch_row returns None. should return None, not crash
def test_get_most_productive_day_no_sessions():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return None, simulating zero study sessions this week
    mock_db.fetch_row.return_value = None

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get most productive day for a user with no sessions
    result = service.get_most_productive_day("test_user")

    # assert that the result is None
    assert result is None

#============test cases for get_high_priority_tasks_percentage method============

# some high priority tasks exist out of a total, should return the correct percentage
def test_get_high_priority_tasks_percentage_normal():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return (high_count, total), 2 high priority out of 4 total
    mock_db.fetch_row.return_value = (2, 4)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get high priority percentage for test_user
    result = service.get_high_priority_tasks_percentage("test_user")

    # assert that the result is the correct percentage (2/4 * 100 = 50.0)
    assert result == 50.0

# no tasks at all this week (total == 0), should return 0 instead of crashing
# with a ZeroDivisionError
def test_get_high_priority_tasks_percentage_zero_total():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return (0, 0), no high priority tasks, no tasks at all
    mock_db.fetch_row.return_value = (0, 0)

    # pass mock database to DashboardService
    service = DashboardService(mock_db)

    # get high priority percentage for a user with no tasks this week
    result = service.get_high_priority_tasks_percentage("test_user")

    # assert that the result is 0
    assert result == 0