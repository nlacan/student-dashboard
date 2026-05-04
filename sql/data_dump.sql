--
-- PostgreSQL database dump
--

\restrict 1HXcBNRcv2jvb0H2BdA7Ng7BosbcT6MTj5YHtlgiQvdbLZouup9GG9HgKc0DZid

-- Dumped from database version 18.3 (Homebrew)
-- Dumped by pg_dump version 18.3 (Homebrew)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: course; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.course (course_id, course_name, professor, room, days, start_time, end_time) FROM stdin;
CS135	Computer Science I	Dr A	WPEB130	MWF	08:00:00	08:50:00
CS202	Computer Science II	Dr B	WPEB130	T/TH	13:30:00	14:45:00
BIOL190	Cell and Molecular Biology	Dr C	OB101	MWF	13:00:00	13:50:00
BIOL191	Organismal Biology	Dr D	OB102	T/TH	12:00:00	13:15:00
ART101	Drawing	Dr E	CFA101	MW	14:30:00	15:45:00
ART107	Design Fundamentals	Dr F	CFA102	F	09:00:00	10:50:00
ECON102	Principles of Microeconomics	Dr G	AB101	MWF	15:00:00	15:50:00
ECON261	Principles of Macroeconomics	Dr H	AB101	T/TH	08:30:00	09:45:00
PSC101	American Politics	Dr I	AB201	MW	16:00:00	17:15:00
PSC211	Comparative Politics	Dr J	AB202	T/TH	07:30:00	08:45:00
ENG101	Composition I	Dr K	AB301	MWF	07:30:00	08:20:00
MATH181	Calculus I	Dr L	AB302	MWF	14:30:00	15:20:00
MUS122	Survey of Jazz	Dr M	CFA103	T/TH	15:00:00	16:15:00
\.


--
-- Data for Name: student; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.student (username, student_id, first_name, last_name, birthdate, password_hash, program_name) FROM stdin;
cs_student	8001555123	Comp	Sci	2003-12-19	$2b$12$L07Oxp6FA78NHHNJiYm0DOnlfG0GrW82VbE7BLNnGGS31ff1dCSGa	Computer Science B.S.
\.


--
-- Data for Name: assessment; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.assessment (username, assessment_name, course_id, description, assessment_type, assessment_date, study_priority_level) FROM stdin;
cs_student	Exam 1	CS135	First exam	Exam	2026-05-08	HIGH
\.


--
-- Data for Name: assignment; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.assignment (username, assignment_name, course_id, description, assignment_type, due_date, finish_priority_level, status) FROM stdin;
cs_student	PA1	CS135	First programming assignment	Homework	2026-05-06	HIGH	unfinished
cs_student	PA1	CS202	Programming assignment 1	Homework	2026-05-12	HIGH	unfinished
cs_student	Lab 1	BIOL190	First lab	Lab	2026-05-08	MEDIUM	unfinished
cs_student	Assignment 1	ECON261	First assignment	Homework	2026-05-06	LOW	finished
\.


--
-- Data for Name: habit; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.habit (username, habit_name, goal, created) FROM stdin;
cs_student	Drink water	8	2026-05-04
\.


--
-- Data for Name: habitlog; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.habitlog (username, habit_name, logged, progress_counter) FROM stdin;
cs_student	Drink water	2026-05-04	4
\.


--
-- Data for Name: studentcourse; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.studentcourse (username, course_id) FROM stdin;
cs_student	CS135
cs_student	CS202
cs_student	BIOL190
cs_student	ECON261
\.


--
-- Data for Name: studysession; Type: TABLE DATA; Schema: public; Owner: nlacanlale
--

COPY public.studysession (username, session_start, session_end, course_id) FROM stdin;
cs_student	2026-05-04 12:00:00	2026-05-04 14:00:00	CS202
\.


--
-- PostgreSQL database dump complete
--

\unrestrict 1HXcBNRcv2jvb0H2BdA7Ng7BosbcT6MTj5YHtlgiQvdbLZouup9GG9HgKc0DZid

