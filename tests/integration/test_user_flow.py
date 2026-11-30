# Integration tests 
# Uses a real test Postgres db, no mocking

import pytest
from auth_service import Authenticator
from profile_service import ProfileService
from dashboard_service import DashboardService
from user_actions_service import UserActionsService
from database import DatabaseService

#============flow 1: register then login============

# register a new user, then log in with those same creds
# should succeed and verify the password correctly against the real db
def test_register_then_login_succeeds():
    return

#============flow 2: complete profile then check it's complete============

# register a test user first (profile fields start empty), call
# complete_profile() with real data, then confirm is_profile_complete()
# returns True and get_profile() returns the exact data you entered
def test_complete_profile_then_check_complete():
    return

#============flow 3: add assignments then check ordering============

# add assignments with a mix of HIGH/MEDIUM/LOW finish_priority_level and
# due dates within the current week, then confirm get_top_tasks() returns
# them in the correct order (HIGH first, then by due_date ascending)
def test_add_assignments_then_get_top_tasks_ordering():
    return

#============flow 4: log habit progress twice, check accumulation============

# add a habit, call log_habit_progress() twice for the same username/habit
# on the same day, then confirm get_habits_in_progress() shows the
# ACCUMULATED total (the ON CONFLICT DO UPDATE SET logic), not just the
# second log overwriting the first
def test_log_habit_progress_twice_accumulates():
    return

#============flow 5: sync external catalog then check courses============

# sync a small test CSV (not the real mock_unr_catalog.csv) into the
# real db, then confirm get_all_unr_courses() returns those rows
# uses the filename param so this test doesn't touch the real catalog file
def test_sync_external_catalog_then_get_all_courses():
    return