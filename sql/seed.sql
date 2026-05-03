-- SAMPLE SEED

-- Students
INSERT INTO Student (username, student_id, first_name, last_name, birthdate, password_hash, program_name)
VALUES
('mikuchan', 1, 'Miku', 'Hatsune', '2003-05-12', '$2b$12$fZQYs4cZUz1hc/d4I8CQXu7ekxn23iAd71gVR3UF6SZj1nPtHKL3q', 'Computer Science B.S.'),
('lukachan', 2, 'Luka', 'Megurine', '2002-11-03', '$2b$12$4IAibfAchWytxvpHgdOpzOLfsOE.Bx3Uiz5rBbOBjAymBTbSvWwi2', 'Biology B.S.');


-- Enrollments
INSERT INTO StudentCourse (username, course_id)
VALUES
('mikuchan', 'CS135'),
('mikuchan', 'CS202'),
('mikuchan', 'MATH181'),

('lukachan', 'BIOL190'),
('lukachan', 'BIOL191'),
('lukachan', 'ENG101');

-- Assignments
INSERT INTO Assignment (username, assignment_name, course_id, description, assignment_type, due_date, finish_priority_level, status)
VALUES
('mikuchan', 'HW1', 'CS135', 'Intro homework', 'Homework', CURRENT_DATE + 1, 'HIGH', 'unfinished'),
('mikuchan', 'Project1', 'CS202', 'Large project', 'Project', CURRENT_DATE + 3, 'HIGH', 'unfinished'),
('mikuchan', 'HW2', 'MATH181', 'Calculus practice', 'Homework', CURRENT_DATE + 5, 'MEDIUM', 'unfinished'),

('lukachan', 'Lab1', 'BIOL190', 'Cell lab', 'Lab', CURRENT_DATE + 2, 'HIGH', 'unfinished'),
('lukachan', 'Essay1', 'ENG101', 'Writing essay', 'Essay', CURRENT_DATE + 4, 'MEDIUM', 'unfinished');

-- Assessments
INSERT INTO Assessment (username, assessment_name, course_id, description, assessment_type, assessment_date, study_priority_level)
VALUES
('mikuchan', 'Midterm', 'CS135', 'Midterm exam', 'Exam', CURRENT_DATE + 3, 'HIGH'),
('mikuchan', 'Quiz1', 'CS202', 'Quiz', 'Quiz', CURRENT_DATE + 6, 'LOW'),

('lukachan', 'Exam1', 'BIOL190', 'Unit exam', 'Exam', CURRENT_DATE + 2, 'HIGH');

-- Habits
INSERT INTO Habit (username, habit_name, goal, created)
VALUES
('mikuchan', 'Study 2h daily', 14, CURRENT_DATE - 10),
('mikuchan', 'No phone study', 10, CURRENT_DATE - 5),

('lukachan', 'Read biology daily', 7, CURRENT_DATE - 8),
('lukachan', 'Morning review', 5, CURRENT_DATE - 3);

-- Habit logs
INSERT INTO HabitLog (username, habit_name, logged, progress_counter)
VALUES
('mikuchan', 'Study 2h daily', CURRENT_DATE - 1, 2),
('mikuchan', 'Study 2h daily', CURRENT_DATE - 2, 2),
('mikuchan', 'No phone study', CURRENT_DATE - 1, 1),

('lukachan', 'Read biology daily', CURRENT_DATE - 1, 1),
('lukachan', 'Morning review', CURRENT_DATE - 2, 1);

-- Study Sessions
INSERT INTO StudySession (username, session_start, session_end, course_id)
VALUES
('mikuchan', NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days' + INTERVAL '2 hours', 'CS135'),
('mikuchan', NOW() - INTERVAL '1 day',  NOW() - INTERVAL '1 day' + INTERVAL '1.5 hours', 'CS202'),
('mikuchan', NOW(), NOW() + INTERVAL '2 hours', 'MATH181'),

('lukachan', NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days' + INTERVAL '1 hour', 'BIOL190'),
('lukachan', NOW() - INTERVAL '1 day', NOW() - INTERVAL '1 day' + INTERVAL '2 hours', 'ENG101');