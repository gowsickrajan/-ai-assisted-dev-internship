-- Phase 3: 10 SQL Queries for the College Sample Database

-- Query 1: Display all students
SELECT id, register_number, name, department_id
FROM students
ORDER BY id;

-- Query 2: Filter students by department (example: CSE)
SELECT s.id, s.register_number, s.name, d.code AS department_code
FROM students s
INNER JOIN departments d ON s.department_id = d.id
WHERE LOWER(d.code) = LOWER('CSE')
ORDER BY s.id;

-- Query 3: Search students by name keyword (example: 'ra')
SELECT id, register_number, name
FROM students
WHERE LOWER(name) LIKE LOWER('%ra%')
ORDER BY id;

-- Query 4: Count students in each department
SELECT d.code AS department_code, d.name AS department_name, COUNT(s.id) AS student_count
FROM departments d
LEFT JOIN students s ON d.id = s.department_id
GROUP BY d.id, d.code, d.name
ORDER BY d.code;

-- Query 5: INNER JOIN students with departments
SELECT s.register_number, s.name AS student_name, d.code AS department_code, d.name AS department_name
FROM students s
INNER JOIN departments d ON s.department_id = d.id
ORDER BY s.id;

-- Query 6: LEFT JOIN students with enrollments (including zero enrollments)
SELECT s.register_number, s.name AS student_name, c.course_code, c.title AS course_title, e.marks
FROM students s
LEFT JOIN enrollments e ON s.id = e.student_id
LEFT JOIN courses c ON e.course_id = c.id
ORDER BY s.id, c.course_code;

-- Query 7: Count students enrolled in each course
SELECT c.course_code, c.title AS course_title, COUNT(e.student_id) AS enrolled_students
FROM courses c
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.course_code, c.title
ORDER BY c.course_code;

-- Query 8: Calculate average marks for each course
SELECT c.course_code, c.title AS course_title, ROUND(AVG(e.marks), 2) AS average_marks
FROM courses c
LEFT JOIN enrollments e ON c.id = e.course_id
GROUP BY c.id, c.course_code, c.title
ORDER BY c.course_code;

-- Query 9: Find students whose average marks exceed a threshold (example: 75)
SELECT s.register_number, s.name AS student_name, ROUND(AVG(e.marks), 2) AS average_marks
FROM students s
INNER JOIN enrollments e ON s.id = e.student_id
GROUP BY s.id, s.register_number, s.name
HAVING AVG(e.marks) > 75
ORDER BY average_marks DESC, s.id;

-- Query 10: Find the department with the highest average student marks
SELECT
    d.code AS department_code,
    d.name AS department_name,
    COUNT(e.id) AS total_enrollments,
    ROUND(AVG(e.marks), 2) AS average_marks
FROM departments d
INNER JOIN students s ON d.id = s.department_id
INNER JOIN enrollments e ON s.id = e.student_id
GROUP BY d.id, d.code, d.name
ORDER BY average_marks DESC
LIMIT 1;
