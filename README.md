# Cloud-Based Student Attendance System

A web-based Student Attendance Management System developed using Python Flask and MySQL. This application helps manage student details, record daily attendance, view attendance records, and calculate attendance percentages.

## Features

- **Student Management:** Add and view student details.
- **Attendance Tracking:** Mark students as Present or Absent.
- **Duplicate Prevention:** Prevents marking attendance more than once for the same student on the same date.
- **Attendance Records:** View previously recorded attendance.
- **Attendance Percentage:** Calculate each student's attendance percentage.
- **Responsive Interface:** Clean and user-friendly design.

## Technologies Used

- Python
- Flask
- MySQL
- HTML
- CSS

## Project Structure

```text
cloud-attendance-system/
│
├── templates/
│   ├── index.html
│   ├── add_student.html
│   ├── attendance.html
│   ├── view_attendance.html
│   └── attendance_percentage.html
│
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/chithambarammaha8/cloud-attendance-system.git
```

### 2. Navigate to the Project Folder

```bash
cd cloud-attendance-system
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up the MySQL Database

Create a database named `cloud_attendance`.

Create the `students` table:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    register_no VARCHAR(50),
    department VARCHAR(100),
    year INT
);
```

Create the `attendance` table:

```sql
CREATE TABLE attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    date DATE,
    status VARCHAR(20),
    FOREIGN KEY (student_id) REFERENCES students(id),
    UNIQUE (student_id, date)
);
```

### 5. Configure Database Password

Set the MySQL password as an environment variable.

**Windows PowerShell:**

```powershell
$env:DB_PASSWORD = "your_mysql_password"
```

Replace `your_mysql_password` with your own MySQL password.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Future Improvements

- User authentication and login.
- Cloud deployment.
- Attendance reports and analytics.
- Export attendance records.

## Project Information

This project was developed as a college team project to simplify student attendance management using web technologies.

**GitHub Repository:** [Cloud-Based Student Attendance System](https://github.com/chithambarammaha8/cloud-attendance-system)
## Application Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Add Student
![Add Student](screenshots/add-student.png)

### Mark Attendance
![Mark Attendance](screenshots/mark-attendance.png)

### View Attendance
![View Attendance](screenshots/view-attendance.png)

### Attendance Percentage
![Attendance Percentage](screenshots/attendance-percentage.png)