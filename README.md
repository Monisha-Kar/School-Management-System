# School Management System

A Python + MySQL based School Management System developed using a Command Line Interface (CLI). The project manages students, staff, attendance, fees, and report cards using a MySQL database.

---

## Features

### Student Management

* Add Student
* View Student Records
* Update Student Details
* Delete Student Records

### Staff Management

* Add Staff
* View Staff Records
* Update Staff Details
* Delete Staff Records

### Fee Management

* Add Fee Records
* View Fee Details
* Update Fee Information
* One Fee Record Per Student
* Foreign Key Validation

### Attendance Management

* Student Attendance Tracking
* Staff Attendance Tracking
* Attendance Update Facility
* Prevent Duplicate Attendance for Same Date

### Report Management

* Add Student Reports
* Automatic Percentage Calculation
* Automatic Grade Generation
* Update Report Cards

---

## Database Tables

* STUDENTS
* STAFF
* FEES
* REPORTS
* STUDENT_ATTENDANCE
* STAFF_ATTENDANCE

---

## Technologies Used

* Python
* MySQL
* MySQL Connector/Python
* SQL
* GitHub

---

## Database Constraints

* Primary Keys
* Foreign Keys
* Unique Constraints
* Phone Number Validation
* Attendance Date Uniqueness
* Cascade Delete Support

---

## Project Structure

```text
School-Management-System
│
├── School_Management_System.py
├── database.sql
├── README.md
└── .gitignore
```

---

## How to Run

### 1. Install MySQL Server

Install and configure MySQL Server on your system.

### 2. Create Database

Execute the SQL script:

```sql
source database.sql;
```

### 3. Install Required Package

```bash
pip install mysql-connector-python
```

### 4. Configure Database Credentials

Update the following section in `School_Management_System.py`:

```python
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sms"
)
```

### 5. Run the Project

```bash
python School_Management_System.py
```

---

## Validation Features

* Valid Student ID Verification
* Valid Staff ID Verification
* Valid Report ID Verification
* Valid Fee ID Verification
* Valid Attendance ID Verification
* Phone Number Validation
* Marks Validation
* Fee Validation
* Attendance Status Validation

---

## Author

**Monisha Kar**
B.Tech CSE (IoT)
Institute of Engineering & Management (IEM), Kolkata
