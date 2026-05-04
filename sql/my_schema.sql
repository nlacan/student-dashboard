-- TABLE SETUP (for myself)

DROP TABLE IF EXISTS HabitLog CASCADE;
DROP TABLE IF EXISTS Habit CASCADE;
DROP TABLE IF EXISTS StudySession CASCADE;
DROP TABLE IF EXISTS Assignment CASCADE;
DROP TABLE IF EXISTS Assessment CASCADE;
DROP TABLE IF EXISTS StudentCourse CASCADE;
DROP TABLE IF EXISTS Course CASCADE;
DROP TABLE IF EXISTS Student CASCADE;

-- Student profiles
CREATE TABLE Student (
    username TEXT PRIMARY KEY,
    student_id BIGINT UNIQUE,
    first_name TEXT,
    last_name TEXT,
    birthdate DATE,
    password_hash TEXT NOT NULL,
    program_name TEXT
);

-- Available courses
-- Options: Computer Science B.S., Biology B.S., Art B.A.,
--          Economics B.A., Political Science B.A.
-- Small selection for simplicity
CREATE TABLE Course (
    course_id TEXT PRIMARY KEY,
    course_name TEXT NOT NULL,
    professor TEXT,
    room TEXT,
    days TEXT,
    start_time TIME,
    end_time TIME
);

-- Enrollments
CREATE TABLE StudentCourse (
    username TEXT,
    course_id TEXT,
    PRIMARY KEY (username, course_id),
    FOREIGN KEY (username) REFERENCES Student(username),
    FOREIGN KEY (course_id) REFERENCES Course(course_id)
);

-- Assignments
CREATE TABLE Assignment (
    username TEXT,
    assignment_name TEXT,
    course_id TEXT,
    description TEXT,
    assignment_type TEXT,
    due_date DATE,
    finish_priority_level TEXT,
    status TEXT,
    PRIMARY KEY (username, course_id, assignment_name),
    FOREIGN KEY (username) REFERENCES Student(username),
    FOREIGN KEY (course_id) REFERENCES Course(course_id)
);

-- Assessments
CREATE TABLE Assessment (
    username TEXT,
    assessment_name TEXT,
    course_id TEXT,
    description TEXT,
    assessment_type TEXT,
    assessment_date DATE,
    study_priority_level TEXT,
    PRIMARY KEY (username, course_id, assessment_name),
    FOREIGN KEY (username) REFERENCES Student(username),
    FOREIGN KEY (course_id) REFERENCES Course(course_id)
);

-- Habits
CREATE TABLE Habit (
    username TEXT,
    habit_name TEXT,
    goal INTEGER,
    created DATE,
    PRIMARY KEY (username, habit_name),
    FOREIGN KEY (username) REFERENCES Student(username)
);

-- Habit logs
CREATE TABLE HabitLog (
    username TEXT,
    habit_name TEXT,
    logged DATE,
    progress_counter INTEGER,
    PRIMARY KEY (username, habit_name, logged),
    FOREIGN KEY (username, habit_name)
        REFERENCES Habit(username, habit_name)
        ON DELETE CASCADE
);

-- Study session logs
CREATE TABLE StudySession (
    username TEXT,
    session_start TIMESTAMP,
    session_end TIMESTAMP,
    course_id TEXT,
    PRIMARY KEY (username, session_start),
    FOREIGN KEY (username) REFERENCES Student(username),
    FOREIGN KEY (course_id) REFERENCES Course(course_id)
);