# F24_BSAI_A_0009_Finalterm

## CampusFix

Campus IT ticket reporting for CS3633. Built with Python 3.12, Django and local Bootstrap 5.

## Run in the VS Code terminal on Windows

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

Open http://127.0.0.1:8000/ to sign in or choose **Sign up free** to create a regular CampusFix account. Use a separate password for this lab demo. The Classroom ZIP includes a local demonstration database. The Git repository excludes the database and credentials. For a fresh database run `python manage.py createsuperuser` with the environment active, then add categories, users and tickets at /admin/.

## Verify

Run `.venv\Scripts\python manage.py test`. To check permissions manually, sign in as one reporter, open another reporter's ticket and append edit/ to the detail URL. The server should return 403. Reporters can update their own tickets.

The ORM examples in queries.txt run in the Django shell. The settings and database are for a local lab demonstration only.

