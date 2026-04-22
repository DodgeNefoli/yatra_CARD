git clone https://github.com/your-username/your-repo.git  
cd your-repo

----------

## 2. Create virtual environment

python -m venv venv

### Activate environment:

**Linux / Mac**

source venv/bin/activate

**Windows**

venv\Scripts\activate

----------

## 3. Install dependencies

pip install -r requirements.txt

----------

## 4. Database setup (IMPORTANT)

###  If using SQLite (default Django)

No setup required. Django will automatically create the database file.

Just continue to next step.

----------

### If using PostgreSQL

You need to:

-   Install PostgreSQL
-   Create a local database
-   Update `settings.py` with your local database credentials:

DATABASES  = {  
  'default': {  
  'ENGINE': 'django.db.backends.postgresql',  
  'NAME': 'your_db_name',  
  'USER': 'your_username',  
  'PASSWORD': 'your_password',  
  'HOST': 'localhost',  
  'PORT': '5432',  
 }  
}

----------

## 5. Create database tables (Migrations)

Run:

python manage.py makemigrations  
python manage.py migrate

This creates all required tables in your local database.

----------

## 6. Create superuser (admin login)

python manage.py createsuperuser

Enter:

-   username
-   email (optional)
-   password

----------

## 7. Run the project

python manage.py runserver

----------

##  Open in browser

http://127.0.0.1:8000/

----------

