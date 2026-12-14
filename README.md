# WatchVault

WatchVault is a web  for watch collectors. Users keep a private record of the watches they own, log each watch's service history, and post watches to a public marketplace when they want to sell them or need them serviced.

A user's collection is private. Other people can only see a watch when its owner posts it as an active listing.

## Tech Stack

- Python / Django
- PostgreSQL
- Django authentication (built-in `User` model)
- HTML / CSS (Django templates)

## Models

### User

Uses Django's built-in `User` model.

| Field | Type | Rules |
| --- | --- | --- |
| `username` | CharField | required, unique, max 150 characters |
| `password` | CharField | required, stored hashed by Django |
| `email` | EmailField | optional |
| `is_staff` | BooleanField | default: False, True for admins |
| `date_joined` | DateTimeField | set automatically |

### Watch

| Field | Type | Rules |
| --- | --- | --- |
| `owner` | ForeignKey (User) | required, on delete: cascade |
| `brand` | CharField | required |
| `model` | CharField | required |
| `reference_number` | CharField | optional |
| `movement` | CharField | automatic or manual or quartz or solar |
| `case_size_mm` | PositiveIntegerField | optional |
| `case_material` | CharField | optional |
| `purchase_price` | DecimalField | optional |
| `purchase_date` | DateField | optional |
| `condition` | CharField | mint or excellent or good or fair |
| `image_url` | URLField | optional |
| `notes` | TextField | optional |
| `created_at` | DateTimeField | set automatically |
| `updated_at` | DateTimeField | updated automatically |

### ServiceRecord

| Field | Type | Rules |
| --- | --- | --- |
| `watch` | ForeignKey (Watch) | required, on delete: cascade |
| `service_date` | DateField | required |
| `service_center` | CharField | required |
| `cost` | DecimalField | optional |
| `description` | TextField | optional |
| `created_at` | DateTimeField | set automatically |

### Listing

| Field | Type | Rules |
| --- | --- | --- |
| `seller` | ForeignKey (User) | required, on delete: cascade |
| `watch` | ForeignKey (Watch) | required, on delete: cascade |
| `listing_type` | CharField | for-sale or service-wanted |
| `asking_price` | DecimalField | optional, for-sale listings only |
| `description` | TextField | optional |
| `status` | CharField | active or closed, default: active |
| `created_at` | DateTimeField | set automatically |

## Entity Relationships

- A **User** owns many **Watches**.
- A **User** posts many **Listings**.
- A **Watch** has many **ServiceRecords**.
- A **Watch** can appear in many **Listings** over time.

```mermaid
erDiagram
    USER ||--o{ WATCH : owns
    USER ||--o{ LISTING : posts
    WATCH ||--o{ SERVICE_RECORD : has
    WATCH ||--o{ LISTING : "is listed in"

    USER {
        int id PK
        string username "required, unique"
        string password "required, hashed"
        string email
        boolean is_staff "True for admins"
        datetime date_joined
    }

    WATCH {
        int id PK
        int owner_id FK "refs USER"
        string brand "required"
        string model "required"
        string reference_number
        string movement "automatic | manual | quartz | solar"
        int case_size_mm
        string case_material
        decimal purchase_price
        date purchase_date
        string condition "mint | excellent | good | fair"
        string image_url
        text notes
        datetime created_at
        datetime updated_at
    }

    SERVICE_RECORD {
        int id PK
        int watch_id FK "refs WATCH"
        date service_date "required"
        string service_center "required"
        decimal cost
        text description
        datetime created_at
    }

    LISTING {
        int id PK
        int seller_id FK "refs USER"
        int watch_id FK "refs WATCH"
        string listing_type "for-sale | service-wanted"
        decimal asking_price "for-sale only"
        text description
        string status "active | closed"
        datetime created_at
    }
```

## User Stories

1. As a visitor, I should be able to sign up with a username and password.
2. As a user, I should be able to log in and log out.
3. As a user, I should be able to add a watch to my collection.
4. As a user, I should be able to see a list of all my watches.
5. As a user, I should be able to view the full details of one of my watches.
6. As a user, I should be able to update a watch's details.
7. As a user, I should be able to delete a watch.
8. As a user, I should be able to add an image URL to a watch.
9. As a user, I should be able to filter my watches by movement type.
10. As a user, I should be able to sort my watches by purchase price or purchase date.
11. As a user, I should be able to see the total purchase value of my collection.
12. As a user, I should be able to add a service record to a watch.
13. As a user, I should be able to see the service history of a watch.
14. As a user, I should be able to delete a service record.
15. As a user, I should not be able to see another user's watch unless it has an active listing.
16. As a visitor, I should be able to browse all active listings.
17. As a user, I should be able to list one of my watches for sale or for service.
18. As a user, I should be able to close my own listing.
19. As an admin, I should be able to close or delete any listing.
20. As an admin, I should be able to see a list of all users.

## Base URL

Local development:

```
http://localhost:8000
```

Production:

```
Coming soon
```

## Routes

### Auth

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| GET | `/` | Public | Home page |
| GET / POST | `/signup/` | Public | Sign up |
| GET / POST | `/auth/login/` | Public | Log in |
| POST | `/auth/logout/` | Authorized | Log out |
| GET | `/dashboard/` | Authorized | User dashboard |

### Watches

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| GET | `/watches/` | Authorized | List my watches |
| GET / POST | `/watches/create/` | Authorized | Add a watch |
| GET | `/watches/<watch_id>/` | Owner | Show watch details |
| GET / POST | `/watches/<watch_id>/update/` | Owner | Update a watch |
| GET / POST | `/watches/<watch_id>/delete/` | Owner | Delete a watch |

### Service Records

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| POST | `/watches/<watch_id>/service-records/` | Owner | Add a service record |
| POST | `/watches/<watch_id>/service-records/<record_id>/delete/` | Owner | Delete a service record |

### Listings

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| GET | `/listings/` | Public | Browse active listings |
| GET | `/listings/<listing_id>/` | Public | Show listing and watch details |
| GET / POST | `/watches/<watch_id>/listings/create/` | Owner | Create a listing for a watch |
| POST | `/listings/<listing_id>/close/` | Seller or Admin | Close a listing |
| POST | `/listings/<listing_id>/delete/` | Seller or Admin | Delete a listing |

### Admin

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| GET | `/admin/` | Admin | Django admin: manage users and listings |

## Getting Started

1. Clone the repo and `cd` into it.

2. Create a `.env` file with these values:

```
DB_NAME=your-db-name
DB_PASSWORD=your-db-password
SECRET_KEY=your-secret-key
```

3. Create a PostgreSQL database with the name you used for `DB_NAME`.

4. Create a virtual environment and activate it:

```bash
python -m venv .venv
source .venv/scripts/activate
```

5. Install the dependencies:

```bash
pip install -r requirements.txt
```

6. Run the migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

7. Run the server:

```bash
python manage.py runserver
```

## Future Enhancements

