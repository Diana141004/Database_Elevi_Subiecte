# School Grades Management System

## 📖 Overview
This project is a comprehensive **Student and Grades Management System** built with Python and Flask. It acts as a digital gradebook, allowing administrators or teachers to seamlessly manage student profiles, school subjects, and exam results. 

The application uses a relational **MySQL** database to interlink students with their respective courses and grades, ensuring data consistency and easy retrieval. It's a full-stack project demonstrating robust backend logic, relational database management, and a clean, user-friendly frontend interface.

## ✨ Key Features
* **Student Management:** Add, view, edit, and delete student records (Name, Class, Email).
* **Subject Management:** Manage school subjects and the professors teaching them.
* **Results & Grading:** Link a student to a specific subject to record an exam date, grade, and personalized teacher feedback.
* **Relational Database:** Uses SQLAlchemy ORM to manage complex table relationships (One-to-Many / Many-to-Many concepts) via Foreign Keys.
* **Form Validation:** Secure and validated data entry using `Flask-WTF` forms.

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **Database:** MySQL, PyMySQL (Driver), Flask-SQLAlchemy (ORM)
* **Forms:** Flask-WTF, WTForms
* **Frontend:** HTML templates (Jinja2)

---

## 🚀 Getting Started

Follow these instructions to run the application on your local machine.

### 1. Prerequisites
You need Python and a local **MySQL server** (like XAMPP, MAMP, or MySQL Workbench) installed.
Install the required Python packages:
`pip install Flask Flask-SQLAlchemy PyMySQL Flask-WTF python-dotenv`

### 2. Database Setup
1. Open your MySQL client and create a new database named `elevi_subiecte`.
2. The application will automatically create the required tables (`elevi`, `subiecte`, `rezultate`) when you first run the app and establish the connection.

### 3. Environment Variables (Security)
Create a `.env` file in the root directory of your project to store your sensitive configuration details securely:

SECRET_KEY=your_very_secret_flask_key_here
DATABASE_URI=mysql+pymysql://your_mysql_username:your_mysql_password@localhost/elevi_subiecte

### 4. Run the Application
Start the development server:
`python main.py`

Open your browser and navigate to `http://127.0.0.1:5000` to access the dashboard.
