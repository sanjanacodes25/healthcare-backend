# Healthcare Backend API

A Django REST Framework backend for managing patients, doctors and mappings.

## Tech Stack
- Django + Django REST Framework
- PostgreSQL
- JWT Authentication (djangorestframework-simplejwt)

## Setup

1. Clone the repo
2. Install dependencies:
pip install -r requirements.txt

3. Create .env file with your database credentials
4. Run migrations:
python manage.py migrate

5. Start server:
python manage.py runserver

## API Endpoints

### Auth
- POST /api/auth/register/
- POST /api/auth/login/

### Patients
- POST   /api/patients/
- GET    /api/patients/
- GET    /api/patients/<id>/
- PUT    /api/patients/<id>/
- DELETE /api/patients/<id>/

### Doctors
- POST   /api/doctors/
- GET    /api/doctors/
- GET    /api/doctors/<id>/
- PUT    /api/doctors/<id>/
- DELETE /api/doctors/<id>/

### Mappings
- POST   /api/mappings/
- GET    /api/mappings/
- GET    /api/mappings/<patient_id>/
- DELETE /api/mappings/delete/<id>/

## Testing
python test_api.py