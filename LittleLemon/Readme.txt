Little Lemon API - Back-End Developer Capstone
==============================================

SETUP
1. python -m venv venv && source venv/bin/activate   (Windows: venv\Scripts\activate)
2. pip install -r requirements.txt
3. Create the MySQL database:  CREATE DATABASE littlelemon;
4. Set the DB_PASSWORD environment variable to your MySQL password before running the project.
5. python manage.py migrate
6. python manage.py runserver

BASE URL: http://127.0.0.1:8000

PATHS TO TEST (Insomnia)
GET    /                                   Static HTML home page (no auth)

-- Registration & authentication (Djoser) --
POST   /auth/users/                        Register. Body: username, password, email
POST   /auth/token/login/                  Login. Body: username, password -> returns auth_token
GET    /auth/users/me/                     Current user (token required)
POST   /auth/token/logout/                 Logout (token required)

-- Protected routes: add header  Authorization: Token <auth_token> --
GET    /restaurant/menu/                   List menu items
POST   /restaurant/menu/                   Create item. Body: title, price, inventory
GET    /restaurant/menu/<id>               Retrieve one item
PUT    /restaurant/menu/<id>               Update item
DELETE /restaurant/menu/<id>               Delete item

GET    /restaurant/booking/tables/         List bookings
POST   /restaurant/booking/tables/         Create. Body: name, no_of_guests, booking_date (e.g. 2026-12-20T19:00:00Z)
GET    /restaurant/booking/tables/<id>/    Retrieve one booking
PUT    /restaurant/booking/tables/<id>/    Update booking
DELETE /restaurant/booking/tables/<id>/    Delete booking

GET    /admin/                             Django admin

UNIT TESTS
python manage.py test
