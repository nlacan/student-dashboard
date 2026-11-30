# Unit tests for Authenticator class

import bcrypt
import psycopg
import pytest

from auth_service import Authenticator
from unittest.mock import MagicMock

#============test cases for loginUser method============

# successful login, should return true and "Login successful!"
def test_login_user_success():
    return

# user not in database, should return false and "User not found."
def test_login_incorrect_password():
    return

# incorrect password, should return false and "Incorrect password."
def test_incorrect_password():
    return

#============test cases for registerUser method============

# successful registration, should return true and "Account created successfully!"
def test_register_user_success():
    return

# username already taken, should return false and "Username already taken."
def test_register_username_taken():
    return