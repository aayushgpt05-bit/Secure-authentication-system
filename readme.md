# 🔒 Secure Authentication System API

A robust, backend authentication system built to handle secure user registration, login, and session management. This API demonstrates modern security practices by utilizing password hashing and JSON Web Tokens (JWT) for stateless authentication.

Developed as a project for the Python Developer Internship at Codec Technologies.

## ✨ Key Features

* **Secure Password Hashing:** Uses `bcrypt` to salt and hash user passwords before storing them in the database, ensuring raw passwords are never exposed.
* **JWT Session Management:** Generates secure JSON Web Tokens via `PyJWT` upon successful login, granting time-limited access to protected routes.
* **Custom Security Middleware:** Implements a Python decorator (`@token_required`) to seamlessly verify token validity and block unauthorized access to protected endpoints.
* **Lightweight Database:** Utilizes SQLite and `Flask-SQLAlchemy` for a portable, zero-configuration database setup.

## 🛠️ Technologies Used

* **Language:** Python 3.x
* **Web Framework:** Flask
* **Database & ORM:** SQLite, Flask-SQLAlchemy
* **Security:** bcrypt, PyJWT

## 🚀 Installation and Setup

Follow these instructions to run the API locally.

**1. Clone the repository or navigate to the project folder:**
```bash
cd secure-auth-system