# UNR STUDENT PRODUCTIVITY DASHBOARD
# The student productivity dashboard is a centralized tracking system
# that allows users to manage and view academic activities along with 
# productivity statistics. Students can track their assignments, any 
# assessments (quizzes, exams, midterms, finals), courses they are registered 
# in, personal habits they want to implement, and study/deep focus sessions. 
# Students will also be able to create a personal account where they can 
# securely access their own information.

from dotenv import load_dotenv
load_dotenv()  # load environment variables from .env file

from database import DatabaseService
from auth_service import Authenticator
from profile_service import ProfileService
from dashboard_service import DashboardService
from user_actions_service import UserActionsService
from ui import CLIService

def main():
    db = DatabaseService()
    auth = Authenticator(db)
    profile = ProfileService(db)
    dashboard = DashboardService(db)
    actions = UserActionsService(db)

    actions.sync_external_catalog()

    cli = CLIService(auth, dashboard, profile, actions)
    
    cli.run()

if __name__ == "__main__":
    main()