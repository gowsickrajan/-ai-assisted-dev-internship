-- Phase 2: Idempotent sample data for departments, students, courses, enrollments

INSERT OR IGNORE INTO departments (code, name) VALUES
    ('CSE', 'Computer Science and Engineering'),
    ('ECE', 'Electronics and Communication Engineering'),
    ('IT', 'Information Technology');

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'CS101', 'Ananya R', id FROM departments WHERE code = 'CSE';

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'CS102', 'Ravi K', id FROM departments WHERE code = 'CSE';

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'EC101', 'Meena S', id FROM departments WHERE code = 'ECE';

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'CS103', 'Karthik M', id FROM departments WHERE code = 'CSE';

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'EC102', 'Deepa V', id FROM departments WHERE code = 'ECE';

INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'IT101', 'Vikram P', id FROM departments WHERE code = 'IT';

-- Student with zero enrollments (for LEFT JOIN testing in Phase 3)
INSERT OR IGNORE INTO students (register_number, name, department_id)
SELECT 'IT102', 'Priya N', id FROM departments WHERE code = 'IT';

INSERT OR IGNORE INTO courses (course_code, title, department_id)
SELECT 'CS201', 'Database Systems', id FROM departments WHERE code = 'CSE';

INSERT OR IGNORE INTO courses (course_code, title, department_id)
SELECT 'CS202', 'Python Programming', id FROM departments WHERE code = 'CSE';

INSERT OR IGNORE INTO courses (course_code, title, department_id)
SELECT 'EC201', 'Digital Electronics', id FROM departments WHERE code = 'ECE';

INSERT OR IGNORE INTO courses (course_code, title, department_id)
SELECT 'IT201', 'Web Development', id FROM departments WHERE code = 'IT';

-- Enrollments (multiple enrollments for several students; Priya N has 0 enrollments)
INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 85 FROM students s, courses c
WHERE s.register_number = 'CS101' AND c.course_code = 'CS201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 90 FROM students s, courses c
WHERE s.register_number = 'CS101' AND c.course_code = 'CS202';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 95 FROM students s, courses c
WHERE s.register_number = 'CS101' AND c.course_code = 'IT201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 80 FROM students s, courses c
WHERE s.register_number = 'CS102' AND c.course_code = 'CS201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 30 FROM students s, courses c
WHERE s.register_number = 'CS102' AND c.course_code = 'CS202';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 70 FROM students s, courses c
WHERE s.register_number = 'EC101' AND c.course_code = 'EC201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 76 FROM students s, courses c
WHERE s.register_number = 'EC101' AND c.course_code = 'CS202';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 60 FROM students s, courses c
WHERE s.register_number = 'CS103' AND c.course_code = 'CS201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 64 FROM students s, courses c
WHERE s.register_number = 'CS103' AND c.course_code = 'IT201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 88 FROM students s, courses c
WHERE s.register_number = 'EC102' AND c.course_code = 'EC201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 92 FROM students s, courses c
WHERE s.register_number = 'IT101' AND c.course_code = 'IT201';

INSERT OR IGNORE INTO enrollments (student_id, course_id, marks)
SELECT s.id, c.id, 84 FROM students s, courses c
WHERE s.register_number = 'IT101' AND c.course_code = 'CS202';
