# Pharmacy Management System - Django

A comprehensive web-based Pharmacy Management System built with Django. This system allows you to manage medicines inventory, record sales, and manage employees.

## Features

### Admin Features
- **Dashboard**: Overview of medicines, employees, sales, and revenue
- **Inventory Management**: Add, update, delete, and search medicines
- **Sales Management**: Record and view all sales transactions
- **Employee Management**: Add and manage employee accounts
- **Low Stock Alerts**: Get notified when medicine stock is low
- **Expiry Alerts**: Track expired medicines

### Employee Features
- **Dashboard**: Personal sales overview
- **Inventory Access**: View and search medicines
- **Sales Recording**: Record sales transactions
- **Personal Sales History**: View their own sales records

## Technology Stack

- **Backend**: Django 4.2
- **Database**: SQLite (default, can be changed to PostgreSQL/MySQL)
- **Frontend**: HTML, CSS, Bootstrap 5
- **Icons**: Font Awesome 6

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Initialize Database with Sample Data

```bash
python manage.py init_db
```

This will create:
- Admin user (username: `admin`, password: `admin`)
- Sample employee (username: `awa111`, password: `password`)
- Sample medicines

### Step 4: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Default Login Credentials

### Admin Account
- **Username**: `admin`
- **Password**: `admin`

### Employee Account
- **Username**: `awa111`
- **Password**: `password`

**Note**: Please change these passwords in production!

## Usage Guide

### For Administrators

1. **Login** with admin credentials
2. **Dashboard**: View system overview with statistics
3. **Inventory Management**:
   - Click "Inventory" in sidebar
   - Add new medicines with the "Add Medicine" button
   - Update or delete existing medicines
   - Search medicines by name, company, or uses
4. **Sales Management**:
   - Click "Sales" in sidebar
   - Record new sales with "Record Sale" button
   - View all sales transactions and total revenue
5. **Employee Management**:
   - Click "Employees" in sidebar
   - Add new employees (username and password auto-generated)
   - View all employees
   - Delete employees when needed

### For Employees

1. **Login** with employee credentials
2. **Dashboard**: View personal sales statistics
3. **Record Sales**:
   - Navigate to Sales
   - Click "Record Sale"
   - Select medicine and enter quantity
   - System automatically calculates total and updates inventory
4. **View Inventory**: Browse available medicines

## Database Models

### Medicine
- Name, Price, Quantity
- Uses, Company Name
- Manufacturing Date, Expiry Date
- Automatic expiry checking

### Employee
- Linked to Django User model
- CNIC (13 digits)
- Contact Number
- Auto-generated username

### Sale
- Medicine reference
- Quantity sold
- Total price (auto-calculated)
- Sold by (employee reference)
- Sale date and time

## Project Structure

```
pharmacy django/
├── manage.py
├── requirements.txt
├── README.md
├── pharmacy_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── pharmacy_app/
    ├── __init__.py
    ├── admin.py
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── management/
    │   └── commands/
    │       └── init_db.py
    └── templates/
        └── pharmacy_app/
            ├── base.html
            ├── login.html
            ├── admin_dashboard.html
            ├── employee_dashboard.html
            ├── inventory_list.html
            ├── medicine_form.html
            ├── medicine_confirm_delete.html
            ├── sales_list.html
            ├── sale_form.html
            ├── employee_list.html
            ├── employee_form.html
            └── employee_confirm_delete.html
```

## Key Features Explained

### Automatic Username Generation
When adding an employee, the system automatically generates a username from their name (first 3 letters after space + random 3-digit number).

### Stock Management
When a sale is recorded, the system automatically:
- Reduces medicine quantity
- Validates sufficient stock is available
- Prevents negative inventory

### Role-Based Access
- **Admin**: Full system access (inventory, sales, employees)
- **Employee**: Limited access (inventory view, own sales)

### Search & Filter
- Search medicines by name, company, or uses
- Low stock alerts (quantity < 10)
- Expired medicine tracking

## Development

### Create Superuser (Alternative to init_db)
```bash
python manage.py createsuperuser
```

### Access Django Admin Panel
Navigate to: `http://127.0.0.1:8000/admin/`

### Run Tests
```bash
python manage.py test
```

## Customization

### Change Database
Edit `pharmacy_project/settings.py` DATABASES setting to use PostgreSQL or MySQL instead of SQLite.

### Styling
The application uses Bootstrap 5 with custom CSS in `templates/pharmacy_app/base.html`. Modify the `<style>` section to change colors and layout.

### Add New Features
1. Create new views in `pharmacy_app/views.py`
2. Add URL patterns in `pharmacy_app/urls.py`
3. Create templates in `pharmacy_app/templates/pharmacy_app/`

## Troubleshooting

### Database Errors
```bash
# Delete database and start fresh
rm db.sqlite3
python manage.py migrate
python manage.py init_db
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Permission Denied
Make sure you're logged in with appropriate credentials (admin for employee management).

## Security Notes

⚠️ **Important for Production:**
1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS`
4. Use strong passwords
5. Configure HTTPS
6. Use environment variables for sensitive data

## License

This project is open source and available for educational purposes.

## Support

For issues or questions, please check the code comments or Django documentation at https://docs.djangoproject.com/
