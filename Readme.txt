Little Lemon - Back-End Developer Capstone (Django REST Framework + MySQL)

SETUP
  1. Create the MySQL database and user (or change USER/PASSWORD in littlelemon/settings.py):
       CREATE DATABASE littlelemon;
       CREATE USER 'admindjango'@'localhost' IDENTIFIED BY 'employee@123!';
       GRANT ALL ON *.* TO 'admindjango'@'localhost';
  2. pipenv install   (or: pip install -r requirements.txt)
  3. python manage.py migrate
  4. python manage.py runserver
  5. Run the unit tests: python manage.py test tests

API PATHS TO TEST (e.g. with Insomnia)

Static HTML
  GET  /restaurant/                              Little Lemon home page (served by Django)

User registration and authentication (djoser)
  POST /auth/users/                              register: username, password, email
  POST /auth/token/login/                        get a token (djoser): username, password
  POST /restaurant/api-token-auth/               get a token (DRF): username, password
  Send the token on every API call as header:   Authorization: Token <your token>

Menu API (authenticated)
  GET, POST          /restaurant/menu/
  GET, PUT, PATCH, DELETE  /restaurant/menu/<id>

Table booking API (authenticated)
  GET, POST          /restaurant/booking/tables/
  GET, PUT, PATCH, DELETE  /restaurant/booking/tables/<id>/

Other
  GET  /restaurant/message/                      protected test endpoint
  GET  /restaurant/booking/users/                list users (authenticated)
