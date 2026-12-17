# Little Lemon API – Back-End Capstone

## SETUP
1. pip install -r requirements.txt
2. Create MySQL database "littlelemon" and update settings.py credentials
3. python manage.py migrate
4. python manage.py runserver

PATHS TO TEST (base: http://127.0.0.1:8000)
GET    /                          Static HTML home page
POST   /auth/users/               Register (username, password, email)
POST   /auth/token/login/         Login, returns auth token
GET    /auth/users/me/            Current user (Token required)
GET    /restaurant/menu/          List menu items
POST   /restaurant/menu/          Create menu item
GET    /restaurant/menu/<id>      Retrieve single item
PUT    /restaurant/menu/<id>      Update item
DELETE /restaurant/menu/<id>      Delete item
GET    /restaurant/booking/tables/        List bookings
POST   /restaurant/booking/tables/        Create booking
PUT    /restaurant/booking/tables/<id>/   Update booking
DELETE /restaurant/booking/tables/<id>/   Delete booking

Header for protected routes: Authorization: Token <your_token>

TESTS
python manage.py test
