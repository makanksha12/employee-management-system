# Employee Management System

A web application to manage employee records, built with Django, MySQL and Bootstrap 5.

## Features
- Register a new employee
- Search an employee by ID and/or name
- View all employees in a table
- Update employee details
- Delete an employee (with a confirmation page)
- Duplicate mobile number and email are not allowed
- Success and error messages for every action

## Technologies Used
- Python
- Django
- MySQL
- HTML, CSS, Bootstrap 5

## Project Structure
- `employees/` - main app (models, views, urls, templates)
- `employee_management_system/` - project settings and main urls
- `static/` - custom CSS
- `database.sql` - creates the MySQL database
- `requirements.txt` - Python packages needed

## How to Run
1. Clone or download this project
2. Install the packages:
   `pip install -r requirements.txt`
3. Create the database: run `database.sql` in MySQL
4. Open `employee_management_system/settings.py` and put your MySQL password in `DATABASES`
5. Create the tables:
   `python manage.py migrate`
6. Start the server:
   `python manage.py runserver`
7. Open `http://127.0.0.1:8000/` in your browser

## Note
The `SECRET_KEY` in `settings.py` is a development key. Change it before deploying the project to a real website.

## Future Improvements
- Server-side validation for age
- Login system for admin
- Pagination for the employee list
- Export employee data to Excel
