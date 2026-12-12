# Manual Verification (`MANUAL_VERIFICATION.md`)

All expected values below were calculated independently from [`sample_data.sql`](sample_data.sql) and compared against the actual outputs observed from [`run_queries.py`](run_queries.py).

## Sample Data Reference Totals
- `CS101` (`Ananya R`, `CSE`): `CS201 = 85`, `CS202 = 90`, `IT201 = 95` -> Avg = `270 / 3 = 90.00`
- `CS102` (`Ravi K`, `CSE`): `CS201 = 80`, `CS202 = 30` -> Avg = `110 / 2 = 55.00`
- `EC101` (`Meena S`, `ECE`): `EC201 = 70`, `CS202 = 76` -> Avg = `146 / 2 = 73.00`
- `CS103` (`Karthik M`, `CSE`): `CS201 = 60`, `IT201 = 64` -> Avg = `124 / 2 = 62.00`
- `EC102` (`Deepa V`, `ECE`): `EC201 = 88` -> Avg = `88 / 1 = 88.00`
- `IT101` (`Vikram P`, `IT`): `IT201 = 92`, `CS202 = 84` -> Avg = `176 / 2 = 88.00`
- `IT102` (`Priya N`, `IT`): `0` enrollments

---

## Query-by-Query Verification

### Query 1: Display all students
- **Expected Result:** `7` students (`CS101 Ananya R`, `CS102 Ravi K`, `EC101 Meena S`, `CS103 Karthik M`, `EC102 Deepa V`, `IT101 Vikram P`, `IT102 Priya N`).
- **Actual Result:**
  ```text
  id | register_number | name      | department_id
  ---+-----------------+-----------+--------------
  1  | CS101           | Ananya R  | 1            
  2  | CS102           | Ravi K    | 1            
  3  | EC101           | Meena S   | 3            
  7  | CS103           | Karthik M | 1            
  8  | EC102           | Deepa V   | 3            
  9  | IT101           | Vikram P  | 6            
  10 | IT102           | Priya N   | 6            
  ```
- **Comparison & Status:** Exact 7-row match -> **PASS**

---

### Query 2: Filter students by department (`CSE`)
- **Expected Result:** `3` CSE students (`CS101 Ananya R`, `CS102 Ravi K`, `CS103 Karthik M`).
- **Actual Result:**
  ```text
  id | register_number | name      | department_code
  ---+-----------------+-----------+----------------
  1  | CS101           | Ananya R  | CSE            
  2  | CS102           | Ravi K    | CSE            
  7  | CS103           | Karthik M | CSE            
  ```
- **Comparison & Status:** Exact 3-row match -> **PASS**

---

### Query 3: Search students by name keyword (`'ra'`)
- **Expected Result:** Names containing `'ra'` (case-insensitive): `Ravi K` (`CS102`) and `Vikram P` (`IT101`) (`2` rows).
- **Actual Result:**
  ```text
  id | register_number | name    
  ---+-----------------+---------
  2  | CS102           | Ravi K  
  9  | IT101           | Vikram P
  ```
- **Comparison & Status:** Exact 2-row match -> **PASS**

---

### Query 4: Count students in each department
- **Expected Result:** `CSE = 3`, `ECE = 2`, `IT = 2`.
- **Actual Result:**
  ```text
  department_code | department_name                           | student_count
  ----------------+-------------------------------------------+--------------
  CSE             | Computer Science and Engineering          | 3            
  ECE             | Electronics and Communication Engineering | 2            
  IT              | Information Technology                    | 2            
  ```
- **Comparison & Status:** Exact counts (`3 + 2 + 2 = 7`) -> **PASS**

---

### Query 5: INNER JOIN students with departments
- **Expected Result:** All `7` students matched to their department code and full department name.
- **Actual Result:** `7` rows (`CS101`->`CSE`, `CS102`->`CSE`, `EC101`->`ECE`, `CS103`->`CSE`, `EC102`->`ECE`, `IT101`->`IT`, `IT102`->`IT`).
- **Comparison & Status:** Exact match -> **PASS**

---

### Query 6: LEFT JOIN students with enrollments (including zero enrollments)
- **Expected Result:** `12` enrollment rows + `1` row for `IT102 Priya N` with `NULL` course and marks = `13` rows total.
- **Actual Result:** `13` rows returned; `IT102 | Priya N | NULL | NULL | NULL` appears at the end.
- **Comparison & Status:** Preserved un-enrolled student accurately -> **PASS**

---

### Query 7: Count students enrolled in each course
- **Expected Result:**
  - `CS201` (`Ananya R`, `Ravi K`, `Karthik M`) = `3`
  - `CS202` (`Ananya R`, `Ravi K`, `Meena S`, `Vikram P`) = `4`
  - `EC201` (`Meena S`, `Deepa V`) = `2`
  - `IT201` (`Ananya R`, `Karthik M`, `Vikram P`) = `3`
- **Actual Result:**
  ```text
  course_code | course_title        | enrolled_students
  ------------+---------------------+------------------
  CS201       | Database Systems    | 3                
  CS202       | Python Programming  | 4                
  EC201       | Digital Electronics | 2                
  IT201       | Web Development     | 3                
  ```
- **Comparison & Status:** Exact match (`3 + 4 + 2 + 3 = 12`) -> **PASS**

---

### Query 8: Calculate average marks for each course
- **Expected Result:**
  - `CS201`: `(85 + 80 + 60) / 3 = 225 / 3 = 75.0`
  - `CS202`: `(90 + 30 + 76 + 84) / 4 = 280 / 4 = 70.0`
  - `EC201`: `(70 + 88) / 2 = 158 / 2 = 79.0`
  - `IT201`: `(95 + 64 + 92) / 3 = 251 / 3 = 83.67`
- **Actual Result:**
  ```text
  course_code | course_title        | average_marks
  ------------+---------------------+--------------
  CS201       | Database Systems    | 75.0         
  CS202       | Python Programming  | 70.0         
  EC201       | Digital Electronics | 79.0         
  IT201       | Web Development     | 83.67        
  ```
- **Comparison & Status:** Exact match -> **PASS**

---

### Query 9: Students with average marks > `75.0` (`GROUP BY` & `HAVING`)
- **Expected Result:** Only `Ananya R` (`90.0`), `Deepa V` (`88.0`), and `Vikram P` (`88.0`) exceed `75.0` (`Meena S` is `73.0`, `Karthik M` is `62.0`, `Ravi K` is `55.0`).
- **Actual Result:**
  ```text
  register_number | student_name | average_marks
  ----------------+--------------+--------------
  CS101           | Ananya R     | 90.0         
  EC102           | Deepa V      | 88.0         
  IT101           | Vikram P     | 88.0         
  ```
- **Comparison & Status:** Exact 3-row match -> **PASS**

---

### Query 10: Department with highest average student marks
- **Expected Result:**
  - `CSE` enrollments (`85, 90, 95, 80, 30, 60, 64`): `504 / 7 = 72.0`
  - `ECE` enrollments (`70, 76, 88`): `234 / 3 = 78.0`
  - `IT` enrollments (`92, 84`): `176 / 2 = 88.0`
  - Highest department = **`IT`** (`Information Technology`, `2` enrollments, `88.0`).
- **Actual Result:**
  ```text
  department_code | department_name        | total_enrollments | average_marks
  ----------------+------------------------+-------------------+--------------
  IT              | Information Technology | 2                 | 88.0         
  ```
- **Comparison & Status:** Exact match -> **PASS**
