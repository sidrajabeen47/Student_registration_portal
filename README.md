# Student Registration Portal (CLI)

A robust, terminal-based CRUD (Create, Read, Update, Delete) application built with Python and MySQL. This system facilitates comprehensive student lifecycle management, including metadata tracking and an image-to-text profile picture storage engine using Base64 encoding.

---

## Key Features

* **Complete CRUD Management:** Provision, query, update, and deprecate student records securely.
* **BLOB-Alternative Image Processing:** Converts binary student profile pictures into ASCII Base64 strings for optimized, standardized database persistence.
* **Dynamic Image Restoration:** Reconstructs and downloads original physical image assets (`.jpeg`) directly from text-based database fields on demand.
* **Data Integrity & Validation:** Built-in safeguards against duplicate unique keys (e.g., email collisions) and invalid datatypes.

---

##  Tech Stack & Core Tools

| Tool / Technology | Purpose |
| :--- | :--- |
| **Python 3.x** | Core application logic and procedural scripting. |
| **MySQL Database** | Relational data persistence engine. |
| **`mysql-connector-python`** | Direct database driver implementation handling connection pooling and query executions. |
| **Base64 (Standard Lib)** | Algorithm for encoding binary media files into transferable text data. |
| **Built-in OS & File I/O** | Secure localized file streaming (`rb`/`wb` modes) for media recovery. |

---

## 📐 System Architecture Flow
[ Local Image File ] ➔ Read Binary ➔ Base64 Encode ➔ [ MySQL Database (TEXT/LONGTEXT) ]
│
[ Restored Image ]   ◀── Write File ◀── Base64 Decode ◀────────────┘

---

## 💻 Database Schema Design

To run this project locally or in a cloud instance, use the following relational layout:

```sql
CREATE DATABASE institute_db;
USE institute_db;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    course VARCHAR(100) NOT NULL,
    profile_picture LONGTEXT NOT NULL
);

Setup and Installation
1. Clone & Prerequisites
Ensure you have Python and MySQL server installed locally, then install the required driver:
pip install mysql-connector-python

2.Configure Credentials
Update the database credentials in the get_connection() function block inside the script:
host="localhost"
user="root"
password="YOUR_PASSWORD_HERE"
database="institute_db"

3. Run the Portal
python your_script_name.py

Skills Demonstrated inside this Project
Database Management: Handled manual state changes, connections, cursor lifetimes, and query parameters via raw SQL statements safely inside Python.

Defensive Exception Handling: Integrated safe runtime block validations (try-except-finally) to prevent data corruption and database lockouts, specifically handling state errors like MySQL Error 1062 (Duplicate Entry).

Serialization Mastery: Bypassed traditional binary stream constraints by leveraging Base64 encoding schemas to standardize asset tracking inside database structures.
