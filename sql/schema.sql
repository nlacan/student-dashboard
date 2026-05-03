-- TABLE SETUP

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

-- Populate Course with selection of available courses
-- Small selection for simplicity
INSERT INTO Course (course_id, course_name, professor, room, days, start_time, end_time)
VALUES

('CS135', 'Computer Science I', 'Dr A', 'WPEB130', 'MWF', '08:00', '08:50'),
('CS202', 'Computer Science II', 'Dr B', 'WPEB130', 'T/TH', '13:30', '14:45'),

('BIOL190', 'Cell and Molecular Biology', 'Dr C', 'OB101', 'MWF', '13:00', '13:50'),
('BIOL191', 'Organismal Biology', 'Dr D', 'OB102', 'T/TH', '12:00', '13:15'),

('ART101', 'Drawing', 'Dr E', 'CFA101', 'MW', '14:30', '15:45'),
('ART107', 'Design Fundamentals', 'Dr F', 'CFA102', 'F', '09:00', '10:50'),

('ECON102', 'Principles of Microeconomics', 'Dr G', 'AB101', 'MWF', '15:00', '15:50'),
('ECON261', 'Principles of Macroeconomics', 'Dr H', 'AB101', 'T/TH', '08:30', '09:45'),

('PSC101', 'American Politics', 'Dr I', 'AB201', 'MW', '16:00', '17:15'),
('PSC211', 'Comparative Politics', 'Dr J', 'AB202', 'T/TH', '07:30', '08:45'),

('ENG101', 'Composition I', 'Dr K', 'AB301', 'MWF', '07:30', '08:20'),
('MATH181', 'Calculus I', 'Dr L', 'AB302', 'MWF', '14:30', '15:20'),
('MUS122', 'Survey of Jazz', 'Dr M', 'CFA103', 'T/TH', '15:00', '16:15');
