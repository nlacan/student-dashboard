import os
import subprocess
import psycopg
from psycopg import errors

# Input and output handling
class CLIService:
    def __init__(self, auth_service, dashboard_service, profile_service, actions_service):
        self.auth = auth_service
        self.dashboard = dashboard_service
        self.profile = profile_service
        self.actions = actions_service
        self.current_user = None

    def run(self):
        running = True

        while running:
            print("\nWelcome to the UNR Productivity Dashboard V2!\n")
            print("===============================================\n")
            choice = self.show_auth_menu()

            # Main user menu
            if choice == "1":
                self.clear_screen()
                loginSuccess = self.handle_login()

                if loginSuccess:
                    self.handle_post_login()

            elif choice == "2":
                self.clear_screen()
                registerSuccess = self.handle_register()
                
                if registerSuccess:
                    self.clear_screen()
                    loginSuccess = self.handle_login()

                    if loginSuccess:
                        self.handle_post_login()


            elif choice == "3":
                self.clear_screen()
                print("\nExiting app...\n")
                running = False

            else:
                self.clear_screen()
                print("\nInvalid option. Please try again.")
                input("\nPress any key to continue...")
                self.clear_screen()

    # Get choice from user
    def show_auth_menu(self):
        print("Select an option:")
        print("[1] Login to existing account")
        print("[2] Create a new account")
        print("[3] Exit app\n")

        return input("> ")

    # Login user using authenticator service
    def handle_login(self):
        print("===== LOGIN =====\n")
        username = input("Enter username: ")
        password = input("Enter password: ")

        loginSuccess, message = self.auth.loginUser(username, password)
        print(f"\n{message}")

        if loginSuccess:
            self.current_user = username
            input("\nPress any key to continue...")
            return True
        
        input("\nPress any key to continue...")
        self.clear_screen()
        return False
    
    # Complete profile if current user logged in but has an empty profile
    def handle_post_login(self):
        self.clear_screen()

        if not self.profile.is_profile_complete(self.current_user):
            self.handle_complete_profile(self.current_user)
            self.clear_screen()

        self.dashboard_loop()
    
    # Register user using authenticator service
    def handle_register(self):
        print("=====REGISTER=====\n")
        username = input("Choose a username: ")
        password = input("Choose a password: ")

        registerSuccess, message = self.auth.registerUser(username, password)
        print(f"\n{message}")
        
        input("\nPress any key to continue...")
        self.clear_screen()

        return registerSuccess
    
    # Complete user's profile (only for newly registered users)
    def handle_complete_profile(self, username):
        print("=====COMPLETE PROFILE=====\n")

        student_id = input("Enter student ID: ")
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        birthdate = input("Enter your birthdate (YYYY-MM-DD): ")

        # Program selection menu
        programs = {
            "1": "Computer Science B.S.",
            "2": "Biology B.S.",
            "3": "Art B.A.",
            "4": "Economics B.A.",
            "5": "Political Science B.A."
        }

        print("\nSelect your program:\n")
        for key, value in programs.items():
            print(f"[{key}] {value}")

        program_choice = input("\nEnter choice: ")

        while program_choice not in programs:
            print("Invalid option. Please try again.")
            program_choice = input("Enter choice: ")

        program = programs[program_choice]

        self.profile.complete_profile(
            username,
            student_id,
            first_name,
            last_name,
            birthdate,
            program
        )

        print("\nProfile completed successfully!")
        input("\nPress any key to continue...")

    # Clear screen helper for readability
    def clear_screen(self):
        subprocess.run("cls" if os.name == "nt" else "clear", shell=True)

    # Weekly dashboard
    def dashboard_loop(self):
        running = True

        while running:
            self.clear_screen()

            print("===== STUDENT DASHBOARD =====\n")

            # Productivity metrics
            assignments = self.dashboard.get_unfinished_assignments_count(self.current_user)
            assessments = self.dashboard.get_upcoming_assessments_count(self.current_user)
            study_hours = self.dashboard.get_total_study_hours(self.current_user)
            high_priority = self.dashboard.get_high_priority_tasks_percentage(self.current_user)
            most_productive_day = self.dashboard.get_most_productive_day(self.current_user)

            # All courses
            print("YOUR COURSES")
            print("----------------------")

            courses = self.dashboard.get_student_courses(self.current_user)

            for c in courses:
                print(f"- {c[0]}")

            print("\nTHIS WEEK'S SUMMARY")
            print("----------------------")
            print(f"Unfinished Assignments: {assignments}")
            print(f"Upcoming Assessments:   {assessments}")
            print(f"Total Study Hours:      {study_hours}")
            print(f"High Priority %:        {high_priority}%")
            print(f"Most Productive Day:    {most_productive_day or 'No sessions yet'}\n")

            # Top 5 tasks
            print("THIS WEEK'S TOP ASSIGNMENTS")
            print("----------------------")
            tasks = self.dashboard.get_top_tasks(self.current_user)

            if not tasks:
                print("No tasks tracked yet.")
            else:
                for t in tasks:
                    print(f"{t[1]} ({t[0]}) - {t[2]}")

            print()

            # 5 in progress habits
            print("HABITS IN PROGRESS")
            print("----------------------")
            habits = self.dashboard.get_habits_in_progress(self.current_user)

            if not habits:
                print("No habits tracked yet.")
            else:
                for h in habits:
                    name = h[0]
                    goal = h[1]
                    progress = h[2]
                    ratio = h[3]
                    print(f"{name}: {progress}/{goal} ({ratio * 100:.0f}%)")

            print("\n==============================")
            print("[1] Manage Tracked Courses")
            print("[2] Manage Assignments")
            print("[3] Manage Assessments")
            print("[4] Manage Habits")
            print("[5] Manage Study Sessions")
            print("[6] Refresh Dashboard")
            print("[7] Logout")

            choice = input("\n> ")

            # Handle user action
            if choice == "1":
                self.manage_courses()
            elif choice == "2":
                self.manage_assignments()
            elif choice == "3":
                self.manage_assessments()
            elif choice == "4":
                self.manage_habits()
            elif choice == "5":
                self.manage_study_sessions()
            elif choice == "6":
                continue
            elif choice == "7":
                self.logout()
                running = False

    # Add, delete, or update assignments
    def manage_assignments(self):
        self.clear_screen()
        print("===== MANAGE ASSIGNMENTS =====\n")
        items = self.actions.get_assignments(self.current_user)
        
        for i, item in enumerate(items):
            print(f"[{i+1}] {item[1]}: {item[2]} | Status: {item[7]} | Due: {item[5]}")
        
        print("\n[A] Add New | [D] Delete | [C] Mark Complete | [B] Back")
        cmd = input("> ").upper()

        if cmd == 'A':
            c_id = input("Course ID: ")
            name = input("Assignment Name: ")
            desc = input("Description: ")
            a_type = input("Type (e.g. Homework): ")
            due = input("Due Date (YYYY-MM-DD): ")
            priority = input("Priority (HIGH/MEDIUM/LOW): ").upper()
            self.actions.add_assignment(self.current_user, c_id, name, desc, a_type, due, priority)
        elif cmd == 'D' or cmd == 'C':
            try:
                idx = int(input("Enter number: ")) - 1
                target = items[idx]
                if cmd == 'D':
                    self.actions.delete_assignment(self.current_user, target[2], target[1])
                else:
                    self.actions.update_assignment_status(self.current_user, target[2], target[1], 'finished')
            except (ValueError, IndexError):
                print("Invalid selection.")
                input("Press any key to continue...")

    # Add assessments
    def manage_assessments(self):
        self.clear_screen()
        print("===== MANAGE ASSESSMENTS =====\n")
        items = self.actions.get_assessments(self.current_user)
        
        for i, item in enumerate(items):
            print(f"[{i+1}] {item[2]} ({item[1]}) | Date: {item[5]}")
        
        print("\n[A] Add New | [B] Back")
        cmd = input("> ").upper()

        if cmd == 'A':
            c_id = input("Course ID: ")
            name = input("Assessment Name: ")
            desc = input("Description: ")
            a_type = input("Type (e.g. Exam): ")
            date = input("Date (YYYY-MM-DD): ")
            priority = input("Study Priority (HIGH/MEDIUM/LOW): ").upper()
            self.actions.add_assessment(self.current_user, c_id, name, desc, a_type, date, priority)

    # Add, log, or delete habits
    def manage_habits(self):
        self.clear_screen()
        print("===== MANAGE HABITS =====\n")
        habits = self.actions.get_habits(self.current_user)
        
        for i, h in enumerate(habits):
            print(f"[{i+1}] {h[1]} (Goal: {h[2]})")
            
        print("\n[A] Add New | [L] Log Progress | [D] Delete | [B] Back")
        cmd = input("> ").upper()

        if cmd == 'A':
            name = input("Habit Name: ")
            goal = int(input("Daily Goal (Must be > 0): "))
            if goal > 0:
                self.actions.add_habit(self.current_user, name, goal)
            else:
                print("Goal must be greater than 0.")
                input("Press any key to continue...")
        elif cmd == 'L':
            try:
                idx = int(input("Enter number to log: ")) - 1
                amt = int(input("Amount to add (e.g. 1): "))
                self.actions.log_habit_progress(self.current_user, habits[idx][1], amt)
            except (ValueError, IndexError):
                print("Invalid input.")
                input("Press any key to continue...")
        elif cmd == 'D':
            try:
                idx = int(input("Enter number to delete: ")) - 1
                self.actions.delete_habit(self.current_user, habits[idx][1])
            except (ValueError, IndexError):
                print("Invalid selection.")
                input("Press any key to continue...")

    # Add or delete study sessions
    def manage_study_sessions(self):
        self.clear_screen()
        print("===== MANAGE STUDY SESSIONS =====\n")
        logs = self.actions.get_study_logs(self.current_user)
        
        for i, log in enumerate(logs):
            print(f"[{i+1}] {log[3]} | Start: {log[1]} | End: {log[2]}")
            
        print("\n[A] Add Log | [D] Delete Log | [B] Back")
        cmd = input("> ").upper()

        if cmd == 'A':
            c_id = input("Course ID: ")
            start = input("Start Time (YYYY-MM-DD HH:MM:SS): ")
            end = input("End Time (YYYY-MM-DD HH:MM:SS): ")
            self.actions.add_study_log(self.current_user, c_id, start, end)
        elif cmd == 'D':
            try:
                idx = int(input("Enter number to delete: ")) - 1
                self.actions.delete_study_log(self.current_user, logs[idx][1])
            except (ValueError, IndexError):
                print("Invalid selection.")
                input("Press any key to continue..")

    # Add/delete courses or sync mock UNR course catalog
    def manage_courses(self):
            self.clear_screen()
            print("===== MY TRACKED COURSES =====\n")
            
            tracked = self.dashboard.get_student_courses(self.current_user)
            
            if not tracked:
                print("You aren't tracking any courses yet.")
            else:
                for i, c in enumerate(tracked):
                    print(f"[{i+1}] {c[0]}")

            print("\n[A] Add Course to Track | [R] Remove Course | [S] Sync with UNR Catalog | [B] Back")
            cmd = input("> ").upper()

            if cmd == 'S':
                self.clear_screen()
                print("===== SYNCING EXTERNAL DATA =====\n")
                print("Accessing external UNR Course Registry...")

                try:
                    self.actions.sync_external_catalog()
                    print("\nSuccess: Local database updated with latest catalog data.")
                except FileNotFoundError:
                    print("\nError: 'mock_unr_catalog.csv' not found. Please ensure the file exists.")
                except Exception as e:
                    print(f"\nAn error occurred: {e}")
                
                input("\nPress any key to continue...")

            elif cmd == 'A':
                self.clear_screen()
                print("===== UNR COURSE CATALOG =====\n")
                catalog = self.actions.get_all_unr_courses()
                
                if not catalog:
                    print("Catalog is empty. Please run 'Sync' [S] first.")
                else:
                    for i, course in enumerate(catalog):
                        print(f"[{i+1}] {course[0]}: {course[1]} (Prof. {course[2]})")
                    
                    try:
                        choice = int(input("\nSelect # to start tracking: ")) - 1
                        selected_id = catalog[choice][0]
                        self.actions.track_course(self.current_user, selected_id)
                        print(f"\nNow tracking {selected_id}!")
                    except psycopg.errors.UniqueViolation:
                        print("\nNotice: You are already tracking this course.")
                    except (ValueError, IndexError):
                        print("\nInvalid selection.")

                input("\nPress any key to continue...")

            elif cmd == 'R':
                if not tracked:
                    print("\nNothing to remove.")
                else:
                    try:
                        choice = int(input("\nSelect # to stop tracking: ")) - 1
                        target_id = tracked[choice][0]
                        self.actions.untrack_course(self.current_user, target_id)
                        print(f"\nStopped tracking {target_id}.")
                    except (ValueError, IndexError):
                        print("\nInvalid selection.")
                
                input("\nPress any key to continue...")

    # Log user out
    def logout(self):
        self.current_user = None
        self.clear_screen()
        print("Successfully logged out!\n")