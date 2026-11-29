# FoodieHub (Django starter)

## Run locally
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Run:
   ```bash
   pip install -r requirements.txt
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
5. Open http://127.0.0.1:8000/

Admin: http://127.0.0.1:8000/admin/

## Included
- Home and restaurant listing
- Registration, login, logout
- Order creation and order list
- Delivery, payment record, reviews and coupons pages
- Django admin management

## Important
This is a learning/demo project. Payment records are simulated; no real payment gateway is connected.
Before public deployment, add production security settings, validation, permissions, tests, and a real payment provider.
