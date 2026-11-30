# Unit tests for ProfileService class

import pytest
from profile_service import ProfileService
from unittest.mock import MagicMock

#============test cases for is_profile_complete method============

# all profile fields filled in, should return True
def test_is_profile_complete_true():
    return

# a field in the row is None (missing), should return False
def test_is_profile_complete_false_missing_field():
    return

# no row at all for that user, should return False (not crash)
def test_is_profile_complete_no_row():
    return

#============test cases for get_profile method============

# profile exists, should return the row's data correctly
def test_get_profile_returns_data():
    return

# profile doesn't exist, should return None (not crash)
def test_get_profile_no_row():
    return