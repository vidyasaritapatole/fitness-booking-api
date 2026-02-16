# ??? Fitness Studio Booking API

A simple Booking API built using **Python + FastAPI** for a fictional fitness studio offering classes like Yoga, HIIT, and Zumba.

---

## ?? Project Overview

This backend API allows users to:

- Sign up and log in using JWT authentication
- View upcoming fitness classes
- Create new classes (authenticated users only)
- Book available class slots
- View their own bookings

The system ensures:

- Secure authentication
- Prevention of overbooking
- Prevention of booking past classes
- Proper timezone handling (IST)
- Clean modular backend structure

---

## ?? Tech Stack

- **Language:** Python  
- **Framework:** FastAPI  
- **Database:** SQLite  
- **ORM:** SQLAlchemy  
- **Authentication:** JWT (OAuth2 Password Flow)  
- **Password Hashing:** bcrypt  
- **Validation:** Pydantic  

---

## ?? Project Structure
fitness-booking-api/
?
??? app/
? ??? main.py
? ??? database.py
? ??? models.py
? ??? schemas.py
? ??? auth.py
? ?
? ??? routers/
? ??? user.py
? ??? classes.py
? ??? booking.py
?
??? requirements.txt
??? README.md


---

## ?? Setup Instructions

### 1?? Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/fitness-booking-api.git
cd fitness-booking-api
2?? Create Virtual Environment
python -m venv venv
Activate:

Windows

venv\Scripts\activate
Mac/Linux

source venv/bin/activate
3?? Install Dependencies
pip install -r requirements.txt
4?? Run the Server
uvicorn app.main:app --reload
Server will run at:

http://127.0.0.1:8000
Swagger documentation:

http://127.0.0.1:8000/docs
?? Authentication Flow
Register using /signup

Login using /login

Click Authorize in Swagger UI

Enter email as username and password

Access protected endpoints

?? API Endpoints
?? User Endpoints
Method	Endpoint	Description
POST	/signup	Register new user
POST	/login	Login and receive JWT token
??? Class Endpoints
Method	Endpoint	Description
POST	/classes/	Create new class (Auth required)
GET	/classes/	View upcoming classes
?? Booking Endpoints
Method	Endpoint	Description
POST	/book/	Book a class (Auth required)
GET	/book/bookings	View bookings of logged-in user
?? Sample API Usage (cURL)
?? Signup
curl -X POST "http://127.0.0.1:8000/signup" \
-H "Content-Type: application/json" \
-d '{
  "name": "Ashish",
  "email": "ashish@test.com",
  "password": "123456"
}'
?? Login
curl -X POST "http://127.0.0.1:8000/login" \
-H "Content-Type: application/x-www-form-urlencoded" \
-d "username=ashish@test.com&password=123456"
?? Create Class
curl -X POST "http://127.0.0.1:8000/classes/" \
-H "Authorization: Bearer YOUR_TOKEN" \
-H "Content-Type: application/json" \
-d '{
  "name": "Yoga Flow",
  "dateTime": "2026-06-20T10:00:00Z",
  "instructor": "John Doe",
  "availableSlots": 10
}'
?? Features Implemented
JWT-based authentication

OAuth2 password flow

Secure password hashing

Protected routes

Slot deduction on booking

Overbooking prevention

Prevention of booking past classes

Timezone management (IST)

Modular and clean project structure

SQLAlchemy ORM relationships

Input validation & error handling

?? Future Improvements
Prevent duplicate booking by same user

Role-based access (Admin)

Pagination for class listing

Unit testing with pytest

PostgreSQL support

Docker containerization

Deployment to cloud platform

????? Author
Backend assignment project built using FastAPI.


---

# ? Before Submitting

1. Replace `YOUR_USERNAME` with your GitHub username.
2. Open it in GitHub and confirm formatting looks clean.
3. Optionally paste into https://readme.so to verify structure.

---

You now have a **clean, professional, submission-ready README.md** ??

If you want, I can now help you:

- Write a strong GitHub repo description
- Prepare submission message
- Prepare interview explanation
- Make it look more “production-grade”

Your move ??
