# Appointment Booking System

The Appointment Booking System is a web-based application built using Flask, SQLite, HTML, CSS, Bootstrap, and JavaScript.  
It allows users to register, log in, book appointments for different services, and view their appointments through a clean and modern user interface.

---

##  Project Overview

Many traditional appointment booking systems are manual and inefficient.  
This project provides an online solution where users can easily manage appointments in a secure and structured way.

This application was developed as an **academic / CS50-style final project** to demonstrate full-stack web development skills.

---

##  Features

- User Registration & Login  
- Session-based Authentication  
- Service-based Appointment Booking  
- Appointment Date Selection  
- View Appointments (User-specific)  
- Clean & Responsive UI using Bootstrap  
- Interactive UI effects (hover, transitions)  
- SQLite Relational Database  

---

##  Technologies Used

- **Frontend:** HTML, CSS, Bootstrap 5, JavaScript  
- **Backend:** Python (Flask)  
- **Template Engine:** Jinja2  
- **Database:** SQLite  
- **Authentication:** Flask Sessions  

---

##  Project Structure
```

appointment_booking_project/
│
├── app.py
├── database.db / database_backup.db
├── requirements.txt
├── README.md
│
├── templates/
│ ├── base.html
│ ├── home.html
│ ├── login.html
│ ├── signup.html
│ ├── booking.html
│ ├── view.html
│ └── contact.html
│
└── static/
├── css/
└── js/
```

markdown
Copy code

---

##  Database Design

=> Users Table
- `id` (Primary Key)
- `username`
- `password`

=> Services Table
- `id` (Primary Key)
- `service_name`

=> Appointments Table
- `id` (Primary Key)
- `name`
- `email`
- `service_id` (Foreign Key → services.id)
- `date`
- `user_id` (Foreign Key → users.id)

=> Relationships
- One User → Many Appointments  
- One Service → Many Appointments  

---

=> ▶️ How to Run the Project

=> Step 1: Install Flask
```bash
pip install flask
Step 2: Run the Application
bash
Copy code
python app.py
Step 3: Open in Browser
```
Copy code
http://127.0.0.1:5000
```
 Usage Flow
Open the website

Register a new account

Login using your credentials

Book an appointment by selecting a service and date

View your booked appointments

=> Future Enhancements
Password hashing for better security

Admin dashboard

Edit & delete appointments

Email notifications

Dark mode

Mobile-first improvements

=> Learning Outcomes
Flask routing and session management

SQLite relational database design

Jinja templating

Bootstrap-based UI development

Full-stack web application workflow

Author:
Sk Sameer
B.Sc Computer Science
Academic / CS50 Final Project
