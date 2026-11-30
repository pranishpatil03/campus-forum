# Campus Forum — Campus Event & Workshop Portal

A Django full-stack project for the PG Computer Science Department, built to meet the ESE FSWD Practical Question 1 requirements.

## Features
- Responsive HTML/CSS landing page and workshop catalogue
- Workshop details and full Django ORM CRUD
- Signup, login and logout
- Profile photo upload/display/replacement (JPG, PNG, WEBP; max 2 MB; Pillow verification)
- Server-side form/model validation and browser-side HTML validation
- Workshop proposal submission
- Pagination (5 workshops per page)
- Django admin, CSRF protection, reusable base template and dynamic status badges
- Ownership checks for editing/deleting workshops

## Run locally (macOS)
```bash
cd Campus Forum
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Important routes
- `/` Home
- `/workshops/` Workshop catalogue
- `/workshops/create/` Create workshop (login required)
- `/proposals/new/` Submit proposal (login required)
- `/accounts/signup/`, `/accounts/login/`, `/accounts/logout/`
- `/profile/` Profile photo management
- `/admin/` Admin panel

## Render deployment
1. Push this folder to a new GitHub repository.
2. Create a Render **PostgreSQL** database and copy its Internal Database URL.
3. Create a Render **Web Service** connected to the repository.
4. Build command: `./build.sh`
5. Start command: `gunicorn workshop_portal.wsgi:application`
6. Add environment variables:
   - `DEBUG=False`
   - `DJANGO_SECRET_KEY` = a long random secret
   - `DATABASE_URL` = Render PostgreSQL Internal Database URL
   - `ALLOWED_HOSTS` = your-service-name.onrender.com
7. Deploy. Create a superuser from the Render Shell using `python manage.py createsuperuser`.

### Media uploads note
The default local media storage is not persistent on a standard Render web service. For profile photos to persist after redeploys/restarts, configure a persistent disk mounted at `/opt/render/project/src/media` or use an external object-storage service and configure Django storage accordingly.

## ESE demo checklist
- Register a user with a valid profile photo; test invalid extension/oversized image.
- Log in and update profile photo.
- Create workshops with valid data; test past dates, zero seats and end time before start time.
- Open workshop catalogue and confirm 5 records per page when enough records exist.
- View, edit and delete a workshop as its creator; test access restrictions using another account.
- Submit a workshop proposal.
- Show Django admin, Git commit history and live hosted URL.
