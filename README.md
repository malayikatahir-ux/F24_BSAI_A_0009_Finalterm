# CampusFix | Campus IT Help Desk

CS3633 Web Programming · Finalterm Lab · F24-BSAI-0009

Students and staff can report an IT issue, check existing reports and edit their own tickets. The project uses Django, Bootstrap 5 and PostgreSQL. The screenshots show a local run with two regular accounts.

![CampusFix sign-in page with the Sahiwal campus logo](docs/login.jpg)

## Run locally in VS Code

Open the folder containing manage.py in PowerShell. Use Python 3.12.

~~~powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
~~~

The Classroom ZIP includes a portable SQLite database with five examples and a separate DEMO_LOGIN.txt for local use. For that version, skip the PostgreSQL configuration and go straight to migrations.

### PostgreSQL setup

For a fresh installation, create an empty database in pgAdmin with a dedicated login as its owner. Put the following settings in a local `.env` beside manage.py. Replace the password placeholder. Keep this file private. Django uses SQLite when the file is absent.

~~~ini
[postgres]
name=campusfix_0009
user=campusfix_app_0009
password=YOUR_LOCAL_PASSWORD
host=127.0.0.1
port=5432
~~~

### Migrations and server

~~~powershell
python manage.py migrate
python manage.py runserver
~~~

Open [CampusFix](http://127.0.0.1:8000/). On a fresh database, sign up as **student1** and **staff1** using separate passwords. Both are regular users. In a second terminal with the environment active, run `python manage.py loaddata demo` once on the empty ticket tables to load two categories and five tickets. Skip this step for the ZIP. Use `python manage.py createsuperuser` to set up [Django admin](http://127.0.0.1:8000/admin/) on a fresh database.

## Walkthrough

### 1. Create an account

The sign-up form checks the username and password. If the username already exists, choose another one or log in.

![Registration form](docs/signup.jpg)

### 2. Report a network issue

As **student1**, choose **New Ticket**. Enter the location and symptoms, select Medium priority and choose Network. Django takes the reporter from the signed-in account.

![Reading room Wi-Fi report before saving](docs/report.jpg)

After saving, ticket **#4** shows the description, reporter and an Edit button.

![Ticket 4 saved by student1](docs/saved.jpg)

### 3. Compare two reports

The second test used **staff1**. The projector in Lab 2 would not start before a practical, so ticket **#5** uses Hardware and High priority.

![Ticket 5 saved by staff1](docs/second.jpg)

**All tickets** shows the newest report first. **My tickets** filters the list by the signed-in reporter. Select a title to read the full report.

![Two new reports above the three initial examples](docs/tickets.jpg)

### 4. Check edit permissions

Opening `/tickets/4/edit/` as **staff1** returned HTTP 403. The view checks the reporter even when someone enters the edit address directly.

![Access denied for a different reporter](docs/denied.jpg)

### 5. Verify the records in pgAdmin

Select campusfix_0009, open Query Tool and run [tickets.sql](docs/tickets.sql). The query joins each ticket to its category and user. The first two rows match the projector and Wi-Fi reports above.

![PostgreSQL Query Tool showing five demo tickets](docs/postgresql.png)

## Tests and ORM

Run `python manage.py test` with SQLite or a PostgreSQL test role that can create a test database. Run the examples in [queries.txt](queries.txt) with `python manage.py shell`.

This is a student lab project. The header uses the Riphah Sahiwal campus logo. The banner is an AI-generated campus illustration.
