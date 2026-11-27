AI Mood Journal Companion

Project Description

AI Mood Journal Companion is a backend API application that allows users to create and manage personal journal entries. It uses a local AI model to analyze journal text and generate mood labels, summaries, reflection questions, and encouragement.

The application is developed using FastAPI, MongoDB, JWT authentication, Argon2 password hashing, and Ollama.

Problem Statement

People may find it difficult to reflect on their daily experiences and understand their emotions. This project provides a simple digital journaling API that helps users record their thoughts and receive AI-generated reflections while keeping journal data protected through user authentication.

Features

User registration and login

JWT-based authentication

Password hashing using Argon2

Create journal entries

Retrieve all journal entries belonging to the logged-in user

Retrieve a specific journal entry

AI-based mood analysis

AI-generated journal summary

AI-generated reflection question

AI-generated encouragement

MongoDB database storage

Local AI processing using Ollama

Technologies Used

Python

FastAPI

MongoDB

PyMongo

JWT Authentication

Argon2

Ollama

Qwen2.5 0.5B

Postman

API Endpoints

Method

Endpoint

Description

POST

/auth/register

Register a new user

POST

/auth/login

Login and obtain access token

POST

/auth/token

Obtain token for OAuth2 authentication

POST

/entries

Create a journal entry

GET

/entries

Retrieve the user's journal entries

GET

/entries/{entry_id}

Retrieve a specific journal entry

GET

/health

Check API health

Installation and Setup

1. Clone the repository

git clone <https://github.com/Jayaraj-08/AI_Mood_Journal_Companion>
cd AI_Mood_Journal_Companion

2. Create a virtual environment

python -m venv .venv

3. Activate the virtual environment

Windows PowerShell:

.venv\Scripts\Activate.ps1

4. Install dependencies

python -m pip install -r requirements.txt

5. Start MongoDB

Make sure MongoDB is installed and running locally.

6. Start Ollama

Install Ollama and download the required model:

ollama pull qwen2.5:0.5b

7. Run the application

python -m uvicorn app.main:app --reload

API Documentation

After starting the application, open:

http://127.0.0.1:8000/docs

The Swagger UI can be used to explore and test the API endpoints.

Testing

The API endpoints were tested using Postman.

The following operations were tested:

User registration

User login

Creating journal entries

Retrieving all journal entries

Retrieving a single journal entry

Invalid journal ID handling

User-specific journal access protection

AI-generated journal analysis

Security

Passwords are hashed before storing them in the database.

JWT authentication is used to protect journal endpoints.

Users can access only their own journal entries.

Invalid or unauthorized journal entry requests return appropriate errors.

Future Improvements

Add a frontend interface

Add mood history and analytics

Improve AI-generated reflections

Add journal search and filtering

Add additional user preferences

Author

Jayaraj P.C.

Electronics and Communication Engineering