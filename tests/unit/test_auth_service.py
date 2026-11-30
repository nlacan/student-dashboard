# Unit tests for Authenticator class

import bcrypt
import psycopg

from auth_service import Authenticator
from unittest.mock import MagicMock

#============test cases for loginUser method============

# successful login, should return true and "Login successful!"
def test_login_user_success():
    mock_db = MagicMock()    # mock database

    # create an actual hashed password for a test user with a salt
    hashed_pw = bcrypt.hashpw("correct_password".encode(), bcrypt.gensalt())

    # mock the fetch_row method to return a tuple with the correct username and hashed password
    mock_db.fetch_row.return_value = ("test_user", hashed_pw.decode())
    
    # pass mock database to Authenticator
    auth = Authenticator(mock_db)

    # login with correct username and password
    success, message = auth.loginUser("test_user", "correct_password")

    # assert correct return values
    assert success is True
    assert message == "Login successful!"

# incorrect password, should return false and "Incorrect password."
def test_login_incorrect_password():
    mock_db = MagicMock()    # mock database

    # create an actual hashed password for a test user with a salt
    hashed_pw = bcrypt.hashpw("correct_password".encode(), bcrypt.gensalt())

    # mock the fetch_row method to return a tuple with the correct username and hashed password
    mock_db.fetch_row.return_value = ("test_user", hashed_pw.decode())
    
    # pass mock database to Authenticator
    auth = Authenticator(mock_db)

    # login with correct username but incorrect password
    success, message = auth.loginUser("test_user", "wrong_password")

    # assert correct return values
    assert success is False
    assert message == "Incorrect password."

# user not in database, should return false and "User not found."
def test_user_not_found():
    mock_db = MagicMock()    # mock database

    # mock the fetch_row method to return None, simulating a non-existent user
    mock_db.fetch_row.return_value = None

    # pass mock database to Authenticator
    auth = Authenticator(mock_db)

    # login with a username that does not exist, any password will do
    success, message = auth.loginUser("non_existent_user", "any_password")

    # assert correct return values
    assert success is False
    assert message == "User not found."


#============test cases for registerUser method============

# successful registration, should return true and "Account created successfully!"
def test_register_user_success():
    mock_db = MagicMock()    # mock database

    # mock the write method to simulate successful insertion, returns None
    mock_db.write.return_value = None

    # pass mock database to Authenticator
    auth = Authenticator(mock_db)

    # register a new user with a unique username
    success, message = auth.registerUser("new_user", "new_password")

    # assert correct return values
    assert success is True
    assert message == "Account created successfully!"

# username already taken, should return false and "Username already taken."
def test_register_username_taken():
    mock_db = MagicMock()    # mock database

    # mock the write method to simulate failed insertion due to unique constraint violation
    mock_db.write.side_effect = psycopg.errors.UniqueViolation("duplicate key")

    # pass mock database to Authenticator
    auth = Authenticator(mock_db)

    # register a new user with a username that already exists
    success, message = auth.registerUser("existing_user", "new_password")

    # assert correct return values
    assert success is False
    assert message == "Username already taken."