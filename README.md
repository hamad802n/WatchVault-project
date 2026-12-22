# WatchVault

## Overview

This repository contains the Python, Django and Postgres app for **WatchVault**.

WatchVault is a website for watch collectors. Users keep a private record of the watches they own, save each watch's service history, and list a watch on a public marketplace when they want to sell it or need it serviced.

A user's collection is private. Other people can only see a watch when its owner lists it on the marketplace. No watch knowledge is needed: every form explains its questions in simple words, and a Watch Guide page explains the watch terms.

## Technologies Used

- Python
- Django
- PostgreSQL
- psycopg2
- python-dotenv
- Django authentication (built-in `User` model)
- HTML and CSS (Django templates)
- JavaScript (top bar that hides on scroll)

## Features

- User registration
- User login and logout
- Pages that need login are protected with `@login_required` and `LoginRequiredMixin`
- Full CRUD on watches: add, view, edit and delete
- Private collection: users only see their own watches
- Service history: add and delete service records for each watch
- Marketplace: list a watch as For Sale or Service Wanted
- Sellers can close or delete their own listings
- Admins can close or delete any listing and manage everything in the Django admin panel
- Watch Guide page that explains watch terms for beginners
- Forms show what went wrong and keep what you typed
- Asks before deleting anything
- Works on desktop, tablet and phone

## Getting Started

### Prerequisites

Install:

- Python 3.12 or newer
- PostgreSQL

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hamad802n/WatchVault-project.git
cd WatchVault-project
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

Open `psql` and create a database:

```sql
CREATE DATABASE watchvault;
```

### 5. Create the environment file

Create `.env` in the root directory:

```env
DB_NAME=watchvault
DB_PASSWORD=your-postgres-password
SECRET_KEY=your-secret-key
```

The app connects as the Postgres user `postgres` on `localhost:5432`, so `DB_PASSWORD` is that user's password.

### 6. Run the migrations

```bash
python manage.py migrate
```

### 7. Create an admin account (optional)

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open `http://localhost:8000` in your browser.
