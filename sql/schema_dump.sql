--
-- PostgreSQL database dump
--

\restrict qD251D2HpgIKqMS56nYbZcIsKPd7YdBST9jX2nP4bWMxfU3uMhXFr7un4PgO4kF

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

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: assessment; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.assessment (
    username text NOT NULL,
    assessment_name text NOT NULL,
    course_id text NOT NULL,
    description text,
    assessment_type text,
    assessment_date date,
    study_priority_level text
);


ALTER TABLE public.assessment OWNER TO nlacanlale;

--
-- Name: assignment; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.assignment (
    username text NOT NULL,
    assignment_name text NOT NULL,
    course_id text NOT NULL,
    description text,
    assignment_type text,
    due_date date,
    finish_priority_level text,
    status text
);


ALTER TABLE public.assignment OWNER TO nlacanlale;

--
-- Name: course; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.course (
    course_id text NOT NULL,
    course_name text NOT NULL,
    professor text,
    room text,
    days text,
    start_time time without time zone,
    end_time time without time zone
);


ALTER TABLE public.course OWNER TO nlacanlale;

--
-- Name: habit; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.habit (
    username text NOT NULL,
    habit_name text NOT NULL,
    goal integer,
    created date
);


ALTER TABLE public.habit OWNER TO nlacanlale;

--
-- Name: habitlog; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.habitlog (
    username text NOT NULL,
    habit_name text NOT NULL,
    logged date NOT NULL,
    progress_counter integer
);


ALTER TABLE public.habitlog OWNER TO nlacanlale;

--
-- Name: student; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.student (
    username text NOT NULL,
    student_id bigint,
    first_name text,
    last_name text,
    birthdate date,
    password_hash text NOT NULL,
    program_name text
);


ALTER TABLE public.student OWNER TO nlacanlale;

--
-- Name: studentcourse; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.studentcourse (
    username text NOT NULL,
    course_id text NOT NULL
);


ALTER TABLE public.studentcourse OWNER TO nlacanlale;

--
-- Name: studysession; Type: TABLE; Schema: public; Owner: nlacanlale
--

CREATE TABLE public.studysession (
    username text NOT NULL,
    session_start timestamp without time zone NOT NULL,
    session_end timestamp without time zone,
    course_id text
);


ALTER TABLE public.studysession OWNER TO nlacanlale;

--
-- Name: assessment assessment_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assessment
    ADD CONSTRAINT assessment_pkey PRIMARY KEY (username, course_id, assessment_name);


--
-- Name: assignment assignment_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assignment
    ADD CONSTRAINT assignment_pkey PRIMARY KEY (username, course_id, assignment_name);


--
-- Name: course course_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.course
    ADD CONSTRAINT course_pkey PRIMARY KEY (course_id);


--
-- Name: habit habit_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.habit
    ADD CONSTRAINT habit_pkey PRIMARY KEY (username, habit_name);


--
-- Name: habitlog habitlog_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.habitlog
    ADD CONSTRAINT habitlog_pkey PRIMARY KEY (username, habit_name, logged);


--
-- Name: student student_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.student
    ADD CONSTRAINT student_pkey PRIMARY KEY (username);


--
-- Name: student student_student_id_key; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.student
    ADD CONSTRAINT student_student_id_key UNIQUE (student_id);


--
-- Name: studentcourse studentcourse_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studentcourse
    ADD CONSTRAINT studentcourse_pkey PRIMARY KEY (username, course_id);


--
-- Name: studysession studysession_pkey; Type: CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studysession
    ADD CONSTRAINT studysession_pkey PRIMARY KEY (username, session_start);


--
-- Name: assessment assessment_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assessment
    ADD CONSTRAINT assessment_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: assessment assessment_username_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assessment
    ADD CONSTRAINT assessment_username_fkey FOREIGN KEY (username) REFERENCES public.student(username);


--
-- Name: assignment assignment_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assignment
    ADD CONSTRAINT assignment_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: assignment assignment_username_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.assignment
    ADD CONSTRAINT assignment_username_fkey FOREIGN KEY (username) REFERENCES public.student(username);


--
-- Name: habit habit_username_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.habit
    ADD CONSTRAINT habit_username_fkey FOREIGN KEY (username) REFERENCES public.student(username);


--
-- Name: habitlog habitlog_username_habit_name_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.habitlog
    ADD CONSTRAINT habitlog_username_habit_name_fkey FOREIGN KEY (username, habit_name) REFERENCES public.habit(username, habit_name) ON DELETE CASCADE;


--
-- Name: studentcourse studentcourse_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studentcourse
    ADD CONSTRAINT studentcourse_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: studentcourse studentcourse_username_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studentcourse
    ADD CONSTRAINT studentcourse_username_fkey FOREIGN KEY (username) REFERENCES public.student(username);


--
-- Name: studysession studysession_course_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studysession
    ADD CONSTRAINT studysession_course_id_fkey FOREIGN KEY (course_id) REFERENCES public.course(course_id);


--
-- Name: studysession studysession_username_fkey; Type: FK CONSTRAINT; Schema: public; Owner: nlacanlale
--

ALTER TABLE ONLY public.studysession
    ADD CONSTRAINT studysession_username_fkey FOREIGN KEY (username) REFERENCES public.student(username);


--
-- PostgreSQL database dump complete
--

\unrestrict qD251D2HpgIKqMS56nYbZcIsKPd7YdBST9jX2nP4bWMxfU3uMhXFr7un4PgO4kF

