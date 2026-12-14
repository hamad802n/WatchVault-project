# Steps to clone template

1. Create folder for your project and cd into it

2. Perform the following commands in the command line
```bash
git clone https://github.com/SEB-16-Bahrain/django-auth-template.git .
rm -rf .git
rm README.md
```

3. Create a .env file with the following values:
```
DB_NAME=your-db-name
DB_PASSWORD=your-db-password
SECRET_KEY=super-secret-password-only-you-know
```
4. Create the database with the name you called it in the previous step

5. Create a virtual environment like follows and activate it
```bash
python -m venv .venv
source .venv/scripts/activate
```
6. Install the dependancies:
```bash
pip install -r requirements.txt
```

7. Make the migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

8. Run the server:
```bash
python manage.py runserver
```

