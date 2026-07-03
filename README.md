# Django Project

A Django web application.

## Prerequisites

Make sure the following software is installed on your computer:

- Python 3.11+ (or the version required by this project)
- Git
- pip (comes with Python)

Check the installed versions:

```bash
python --version
pip --version
git --version
```

---

# 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-folder>
```

---

# 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
```

### Linux / macOS

```bash
python3 -m venv venv
```

---

# 3. Activate the Virtual Environment

### Windows (CMD)

```cmd
venv\Scripts\activate
```

### Windows (PowerShell)

```powershell
venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
source venv/bin/activate
```

After activation, your terminal should display something like:

```text
(venv)
```

---

# 4. Upgrade pip

```bash
python -m pip install --upgrade pip
```

---

# 5. Install Project Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, create one using:

```bash
pip freeze > requirements.txt
```

---

# 6. Create Environment Variables

Create a `.env` file in the project root.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True

ALLOWED_HOSTS=127.0.0.1,localhost

DB_NAME=your_database
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

Update the values according to your environment.

---

# 7. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

# 8. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

---

# 9. Collect Static Files (Production)

```bash
python manage.py collectstatic
```

For development, this step is usually not required.

---

# 10. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

```
http://127.0.0.1:8000/
```

Admin panel:

```
http://127.0.0.1:8000/admin/
```

---

# Project Structure

```
project/
│
├── app/
├── config/
├── static/
├── media/
├── templates/
├── requirements.txt
├── manage.py
├── .env
└── README.md
```

---

# Common Commands

### Make Migrations

```bash
python manage.py makemigrations
```

### Apply Migrations

```bash
python manage.py migrate
```

### Start Development Server

```bash
python manage.py runserver
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Collect Static Files

```bash
python manage.py collectstatic
```

### Run Tests

```bash
python manage.py test
```

### Show Installed Apps

```bash
python manage.py shell
```

---

# Deactivate Virtual Environment

```bash
deactivate
```

---

# Troubleshooting

## ModuleNotFoundError

Reinstall dependencies:

```bash
pip install -r requirements.txt
```

---

## Migration Issues

Delete old migration files (except `__init__.py`) only if starting a fresh project, then run:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## Port Already in Use

Run Django on another port:

```bash
python manage.py runserver 8001
```

---

# Updating Dependencies

After installing new packages:

```bash
pip freeze > requirements.txt
```

---

# License

Specify your project license here.

---

# Author

Your Name