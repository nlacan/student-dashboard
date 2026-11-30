# Unit tests for UserActionsService class

import psycopg

from user_actions_service import UserActionsService
from unittest.mock import MagicMock, ANY

#============test cases for get_assignments method============

# assignments exist, should return them
def test_get_assignments_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list with one assignment tuple
    mock_db.fetch_all.return_value = [("test_user", "CS302", "hw1", "desc", "homework", "2026-12-01", "high", "unfinished")]

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get assignments for test_user
    result = service.get_assignments("test_user")

    # assert that the result matches the mocked data
    assert result == [("test_user", "CS302", "hw1", "desc", "homework", "2026-12-01", "high", "unfinished")]

# no assignments, should return an empty list (not crash)
def test_get_assignments_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no assignments
    mock_db.fetch_all.return_value = []

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get assignments for a user with none
    result = service.get_assignments("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for add_assignment method============

# adding an assignment should call db.write with the correct query and parameters
def test_add_assignment_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # add assignment with test data
    service.add_assignment("test_user", "CS302", "hw1", "desc", "homework", "2026-12-01", "high")

    # add_assignment should call db.write exactly once with the correct parameters
    # any query since query is hardcoded, but parameters should match the test data
    mock_db.write.assert_called_once_with(
        ANY, ("test_user", "CS302", "hw1", "desc", "homework", "2026-12-01", "high")
    )

# adding an assignment with a course_id that doesn't exist, should propagate the FK violation
# (known issue: app doesn't validate course_id before inserting, crashes instead of a clean error message)
def test_add_assignment_invalid_course_id():
    mock_db = MagicMock()    # mock database

    # make db.write raise a foreign key violation when called, simulating an invalid course_id
    mock_db.write.side_effect = psycopg.errors.ForeignKeyViolation("Key (course_id)=(999) is not present in table \"course\".")

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # add assignment with a course_id that doesn't exist, should raise the same exception
    try:
        service.add_assignment("test_user", "999", "hw1", "desc", "homework", "2026-12-01", "high")
        assert False, "expected exception not raised"
    except psycopg.errors.ForeignKeyViolation:
        pass

#============test cases for delete_assignment method============

# deleting an assignment should call db.write with the correct query and parameters
def test_delete_assignment_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # delete assignment with test data
    service.delete_assignment("test_user", "CS302", "hw1")

    # delete_assignment should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "CS302", "hw1"))

#============test cases for update_assignment_status method============

# updating an assignment's status should call db.write with the correct query and parameters
def test_update_assignment_status_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # update status with test data
    service.update_assignment_status("test_user", "CS302", "hw1", "finished")

    # update_assignment_status should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("finished", "test_user", "CS302", "hw1"))

#============test cases for get_assessments method============

# assessments exist, should return them
def test_get_assessments_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list with one assessment tuple
    mock_db.fetch_all.return_value = [("test_user", "exam1", "CS302", "desc", "exam", "2026-12-05", "high")]

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get assessments for test_user
    result = service.get_assessments("test_user")

    # assert that the result matches the mocked data
    assert result == [("test_user", "exam1", "CS302", "desc", "exam", "2026-12-05", "high")]

# no assessments, should return an empty list (not crash)
def test_get_assessments_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no assessments
    mock_db.fetch_all.return_value = []

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get assessments for a user with none
    result = service.get_assessments("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for add_assessment method============

# adding an assessment should call db.write with the correct query and parameters
def test_add_assessment_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # add assessment with test data
    service.add_assessment("test_user", "CS302", "exam1", "desc", "exam", "2026-12-05", "high")

    # add_assessment should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(
        ANY, ("test_user", "CS302", "exam1", "desc", "exam", "2026-12-05", "high")
    )

#============test cases for get_habits method============

# habits exist, should return them
def test_get_habits_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list with one habit tuple
    mock_db.fetch_all.return_value = [("test_user", "drink water", 8, "2026-11-01")]

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get habits for test_user
    result = service.get_habits("test_user")

    # assert that the result matches the mocked data
    assert result == [("test_user", "drink water", 8, "2026-11-01")]

# no habits, should return an empty list (not crash)
def test_get_habits_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no habits
    mock_db.fetch_all.return_value = []

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get habits for a user with none
    result = service.get_habits("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for add_habit method============

# adding a habit should call db.write with the correct query and parameters
# side note: the CURRENT_DATE in the query is handled by postgres, not python, so this unit test only confirms the right
# query/params were sent
def test_add_habit_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # add habit with test data
    service.add_habit("test_user", "drink water", 8)

    # add_habit should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "drink water", 8))

#============test cases for delete_habit method============

# deleting a habit should call db.write with the correct query and parameters
def test_delete_habit_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # delete habit with test data
    service.delete_habit("test_user", "drink water")

    # delete_habit should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "drink water"))

#============test cases for log_habit_progress method============

# logging habit progress should call db.write with the correct query and parameters
# sidenote: the actual ON CONFLICT accumulation (progress_counter += new value) happens
# in postgres itself, not in python, so this unit test only confirms the right
# query/params were sent
def test_log_habit_progress_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # log habit progress with test data
    service.log_habit_progress("test_user", "drink water", 2)

    # log_habit_progress should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "drink water", 2))

#============test cases for get_study_logs method============

# study logs exist, should return them
def test_get_study_logs_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list with one study session tuple
    mock_db.fetch_all.return_value = [("test_user", "2026-11-29 10:00:00", "2026-11-29 11:00:00", "CS302")]

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get study logs for test_user
    result = service.get_study_logs("test_user")

    # assert that the result matches the mocked data
    assert result == [("test_user", "2026-11-29 10:00:00", "2026-11-29 11:00:00", "CS302")]

# no study logs, should return an empty list (not crash)
def test_get_study_logs_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no study logs
    mock_db.fetch_all.return_value = []

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get study logs for a user with none
    result = service.get_study_logs("test_user")

    # assert that the result is an empty list
    assert result == []

#============test cases for add_study_log method============

# logging a study session should call db.write with the correct query and parameters
def test_add_study_log_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # add study log with test data
    service.add_study_log("test_user", "CS302", "2026-11-29 10:00:00", "2026-11-29 11:00:00")

    # add_study_log should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(
        ANY, ("test_user", "CS302", "2026-11-29 10:00:00", "2026-11-29 11:00:00")
    )

#============test cases for delete_study_log method============

# deleting a study log should call db.write with the correct query and parameters
def test_delete_study_log_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # delete study log with test data
    service.delete_study_log("test_user", "2026-11-29 10:00:00")

    # delete_study_log should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "2026-11-29 10:00:00"))

#============test cases for get_all_unr_courses method============

# courses exist, should return them
def test_get_all_unr_courses_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return a list with one course tuple
    mock_db.fetch_all.return_value = [("CS302", "Software Engineering", "Prof X")]

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get all unr courses
    result = service.get_all_unr_courses()

    # assert that the result matches the mocked data
    assert result == [("CS302", "Software Engineering", "Prof X")]

# no courses, should return an empty list (not crash)
def test_get_all_unr_courses_empty():
    mock_db = MagicMock()    # mock database

    # mock the fetch_all method to return an empty list, simulating no courses
    mock_db.fetch_all.return_value = []

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # get all unr courses when there are none
    result = service.get_all_unr_courses()

    # assert that the result is an empty list
    assert result == []

#============test cases for track_course method============

# tracking a course should call db.write with the correct query and parameters
def test_track_course_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # track course with test data
    service.track_course("test_user", "CS302")

    # track_course should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "CS302"))

#============test cases for untrack_course method============

# untracking a course should call db.write with the correct query and parameters
def test_untrack_course_calls_write():
    mock_db = MagicMock()    # mock database

    # pass mock database to UserActionsService
    service = UserActionsService(mock_db)

    # untrack course with test data
    service.untrack_course("test_user", "CS302")

    # untrack_course should call db.write exactly once with the correct parameters
    mock_db.write.assert_called_once_with(ANY, ("test_user", "CS302"))

# sidenote: sync_external_catalog() is not unit tested here because it does real file I/O
# will be covered in integration tests