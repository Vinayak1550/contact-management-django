# Contact Management System (Django)

A full-stack contact management web application built with **Python Django**, based on the Contact Details Management module I developed during my internship at RISS Technologies, Kannur.

## Features

- User authentication (login/logout) — each user sees only their own contacts
- Full CRUD: add, view, update, and delete contacts
- Search contacts by name, email, or phone
- Contact photo upload and retrieval
- Pagination, Bootstrap UI, Django admin integration
- Automated tests for views, ownership isolation, and search

## Tech Stack

Python · Django · SQLite (MySQL-ready) · HTML · CSS · Bootstrap · JavaScript

## How It Works

1. The user submits a form in the browser (POST request).
2. The Django **view** validates the data using a ModelForm.
3. The **model** saves the contact to the database through Django's ORM.
4. Django renders a **template** with the updated contact list as the response.

## Run Locally

git clone https://github.com/Vinayak1550/contact-management-django.git
cd contact-management-django
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Open http://127.0.0.1:8000/ and log in.

## Tests

python manage.py test

## Author

**Vinayak M Nair** — Final-year B.Tech CSE student
[LinkedIn](https://www.linkedin.com/in/vinayak-m-nair) · vinayakmnair285@gmail.com
