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

## Database Models

### User

Uses Django's built-in `User` model.

| Field         | Type    | Rules                             |
| ------------- | ------- | --------------------------------- |
| `username`    | String  | Required, unique, max 150         |
| `password`    | String  | Required, hashed                  |
| `email`       | String  | Optional                          |
| `is_staff`    | Boolean | Default `False`, `True` for admin |
| `date_joined` | Date    | Generated automatically           |

### Watch

| Field              | Type             | Rules                                         |
| ------------------ | ---------------- | --------------------------------------------- |
| `owner`            | Reference (User) | Required, deleted with the user               |
| `brand`            | String           | Required, max 80                              |
| `model`            | String           | Required, max 80                              |
| `reference_number` | String           | Optional, max 50                              |
| `movement`         | String           | `automatic`, `manual`, `quartz` or `solar`    |
| `case_size_mm`     | Number           | Optional, whole number                        |
| `case_material`    | String           | Optional, max 50                              |
| `purchase_price`   | Decimal          | Optional                                      |
| `purchase_date`    | Date             | Optional                                      |
| `condition`        | String           | `mint`, `excellent`, `good` or `fair`         |
| `image_url`        | String           | Optional, must be a link                      |
| `notes`            | String           | Optional                                      |
| `created_at`       | Date             | Generated automatically                       |
| `updated_at`       | Date             | Generated automatically                       |

### ServiceRecord

| Field            | Type              | Rules                            |
| ---------------- | ----------------- | -------------------------------- |
| `watch`          | Reference (Watch) | Required, deleted with the watch |
| `service_date`   | Date              | Required                         |
| `service_center` | String            | Required, max 100                |
| `cost`           | Decimal           | Optional                         |
| `description`    | String            | Optional                         |
| `created_at`     | Date              | Generated automatically          |

### Listing

| Field          | Type              | Rules                                |
| -------------- | ----------------- | ------------------------------------ |
| `seller`       | Reference (User)  | Required, deleted with the user      |
| `watch`        | Reference (Watch) | Required, deleted with the watch     |
| `listing_type` | String            | `for-sale` or `service-wanted`       |
| `asking_price` | Decimal           | Optional                             |
| `description`  | String            | Optional                             |
| `status`       | String            | `active` or `closed`, default active |
| `created_at`   | Date              | Generated automatically              |

## User Stories

1. As a visitor, I should be able to sign up with a username and password.
2. As a user, I should be able to log in and log out.
3. As a user, I should be able to add a watch to my collection.
4. As a user, I should be able to see a list of all my watches.
5. As a user, I should be able to view the full details of one of my watches.
6. As a user, I should be able to edit a watch's details.
7. As a user, I should be able to delete a watch.
8. As a user, I should be able to add a picture link to a watch.
9. As a user, I should be able to add a service record to a watch.
10. As a user, I should be able to see the service history of a watch.
11. As a user, I should be able to delete a service record.
12. As a user, I should not be able to see another user's watch unless it is listed on the marketplace.
13. As a visitor, I should be able to browse all active listings.
14. As a user, I should be able to list one of my watches for sale or for service.
15. As a user, I should be able to close or delete my own listing.
16. As a beginner, I should be able to read a simple guide that explains watch terms.
17. As a user, I should be asked to confirm before anything is deleted.
18. As an admin, I should be able to close or delete any listing.
19. As an admin, I should be able to manage users, watches and listings in the Django admin panel.

## Entity Relationships

- A **User** owns many **Watches**.
- A **User** posts many **Listings**.
- A **Watch** has many **ServiceRecords**.
- A **Watch** can appear in many **Listings** over time.

![WatchVault ERD](assets/erd.png)

## Extra Stuff I Learned

- **Date picker:** I learned how to turn a date field into a pop-up calendar using a form widget. [Django docs](https://docs.djangoproject.com/en/stable/ref/forms/widgets/)
- **Form labels and hints:** I learned how to give form fields simple labels and help text. [Django docs](https://docs.djangoproject.com/en/stable/topics/forms/modelforms/)
- **Signup form:** I learned how to build my own signup form on top of `UserCreationForm`. [Django docs](https://docs.djangoproject.com/en/stable/topics/auth/default/)
- **Owner and admin checks:** I learned how to let users change only their own watches, and let admins (`is_staff`) manage any listing. [Django docs](https://docs.djangoproject.com/en/stable/ref/contrib/auth/)
- **Confirm before delete:** I learned how to show a pop-up that asks before deleting something. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm)
- **Live clock:** I learned how to add a free clock to a page with an `<iframe>`. [timeanddate.com](https://www.timeanddate.com/clocks/free.html)
- **CSS grid:** I learned how to lay out cards and panels in a grid. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Basic_concepts)
- **Sticky top bar:** I learned how to keep the top bar at the top of the screen. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position)
- **Gradients:** I learned how to fade the homepage panels to dark. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/gradient/linear-gradient)
- **Phone and tablet layout:** I learned how to use media queries so pages fit smaller screens. [MDN](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media)
- **Hide the bar on scroll:** I learned how to use JavaScript to hide the top bar when scrolling down and show it when scrolling up. [MDN](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener)
- **Watch photos:** I learned where to find free photos for the sample listings. [Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Wristwatches)
