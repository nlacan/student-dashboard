# Unit tests for ProfileService class

from profile_service import ProfileService
from unittest.mock import MagicMock, ANY

#============test cases for complete_profile method============

# profile completed successfully, should call db.write with correct query and parameters
def test_complete_profile_db_write_success():
    mock_db = MagicMock()    # mock database

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # complete profile with test data
    profile_service.complete_profile("test_user", "0123456789", "test_first", "test_last", "2000-01-01", "test_program")

    # complete_profile should call db.write exactly once with the correct parameters
    # any query since query is harcoded in ProfileService, but parameters should match the test data
    mock_db.write.assert_called_once_with(ANY, ("0123456789", "test_first", "test_last", "2000-01-01", "test_program", "test_user"))    

# profile completion fails for some reason (db.write raises exception), should propagate the exception
def test_complete_profile_db_write_exception():
    mock_db = MagicMock()    # mock database

    # make db.write raise an exception when called
    mock_db.write.side_effect = Exception("some database write error")

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # complete profile with test data, should raise the same exception
    try:
        profile_service.complete_profile("test_user", "0123456789", "test_first", "test_last", "2000-01-01", "test_program")
        assert False, "expected exception not raised"
    except Exception as e:
        assert str(e) == "some database write error"

#============test cases for get_profile method============

# profile exists, should return the row's data correctly
def test_get_profile_returns_data():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with the profile data
    mock_db.fetch_row.return_value = ("test_user", "0123456789", "test_first", "test_last", "2000-01-01", "test_program")

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # get profile for test_user
    result = profile_service.get_profile("test_user")

    # assert that the result matches the mocked data
    assert result == ("test_user", "0123456789", "test_first", "test_last", "2000-01-01", "test_program")

# profile doesn't exist, should return None (not crash)
def test_get_profile_no_row():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return None, simulating a non-existent profile
    mock_db.fetch_row.return_value = None

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # get profile for a user that doesn't exist
    result = profile_service.get_profile("non_existent_user")

    # assert that the result is None
    assert result is None

#============test cases for is_profile_complete method============

# all profile fields filled in, should return True
def test_is_profile_complete_true():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with all fields filled in
    mock_db.fetch_row.return_value = ("0123456789", "test_first", "test_last", "2000-01-01", "test_program")

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # check if profile is complete for test_user
    result = profile_service.is_profile_complete("test_user")

    # assert that the result is True
    assert result is True

# a field in the row is None (missing), should return False
def test_is_profile_complete_false_missing_field():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return a tuple with one field as None
    mock_db.fetch_row.return_value = ("0123456789", "test_first", None, "2000-01-01", "test_program")

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # check if profile is complete for test_user
    result = profile_service.is_profile_complete("test_user")

    # assert that the result is False
    assert result is False

# no row at all for that user, should return False (not crash)
def test_is_profile_complete_no_row():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return None, simulating a non-existent profile
    mock_db.fetch_row.return_value = None

    # pass mock database to ProfileService
    profile_service = ProfileService(mock_db)

    # check if profile is complete for a user that doesn't exist
    result = profile_service.is_profile_complete("non_existent_user")

    # assert that the result is False
    assert result is False