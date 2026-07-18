# IT Asset Management System

A simple command-line application built with **Python** and **MySQL** to help manage company employees and their assigned IT assets.

The system allows users to manage employee records and company devices through an interactive terminal menu. It was developed as a practice project to improve Python programming, SQL database management, and CRUD (Create, Read, Update, Delete) operations.

---

## Features

### Employee Management

* Add new employees
* View all employees
* Update employee information
* Delete employee records

### Device Management

* Register new IT devices
* Assign devices to employees
* View all registered devices
* Update device information
* Delete devices

### Database Integration

* MySQL database connection
* Data stored permanently
* SQL queries using `mysql-connector-python`

---

## Technologies Used

* Python 3
* MySQL
* mysql-connector-python

---

## Project Structure

```
IT-Asset-Management/
│
├── IT-Asset-Management.py
├── README.md
└── Database (MySQL)
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/IT-Asset-Management.git
```

Install the required package:

```bash
pip install mysql-connector-python
```

Configure your MySQL connection inside the Python file:

```python
host = "localhost"
user = "your_username"
password = "your_password"
database = "it_asset_management"
```

Run the application:

```bash
python IT-Asset-Management.py
```

---

## Skills Demonstrated

* Python Programming
* Object-Oriented Program Organization
* CRUD Operations
* SQL Queries
* MySQL Database Integration
* Terminal-Based Application Development

---

## Future Improvements

* Search employees and devices
* Input validation
* Reports and statistics
* Authentication (Login System)
* Export data to CSV or Excel
* Graphical User Interface (GUI)

---

## Author

Developed by **Riyad** as a personal learning project to practice Python and database management.
