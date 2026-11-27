# AI Mood Journal Companion

A private, API-only journal application. A user registers, logs in, submits a daily reflection, and receives a local AI-generated mood label, short summary, reflection question, and encouragement.

## Stack
- Python 3.11+
- FastAPI + Uvicorn
- MongoDB + PyMongo
- JWT authentication
- Argon2 password hashing
- Ollama (`qwen2.5:0.5b`)
- Postman

## Windows setup
1. Install Python 3.11 or newer, MongoDB Community Server, MongoDB Compass, and Ollama.
2. Start MongoDB service.
3. Open this folder in VS Code and terminal.
4. Create/activate environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

5. Copy `.env.example` to `.env` and set a long random `JWT_SECRET`.
6. In a terminal, download the local model and start Ollama:

```powershell
ollama pull qwen2.5:0.5b
ollama serve
```

If Ollama is already running in the background, do not start a second `ollama serve` process.

7. Run the API from the project root:

```powershell
uvicorn app.main:app --reload
```

8. Open http://127.0.0.1:8000/docs

## Endpoints
- `GET /health` - health check
- `POST /auth/register` - create account
- `POST /auth/login` - get JWT
- `POST /entries` - create journal entry and get AI response (Bearer token)
- `GET /entries` - list only your own entries (Bearer token)
- `GET /entries/{id}` - read only your own entry (Bearer token)

## Test flow
1. Register with email and password (minimum 8 characters).
2. Login and copy `access_token`.
3. In Swagger, click **Authorize** and paste the token (without typing `Bearer` if Swagger adds it automatically).
4. Create an entry. `entry_text` must be 30-3000 characters.
5. List entries and open one entry by ID.

Postman collection: `postman/AI_Mood_Journal_Companion.postman_collection.json`

## Security
- Passwords are stored as Argon2 hashes, never plain text.
- Protected routes require a JWT.
- Every journal query filters by the logged-in user's ID.
- Never upload `.env`, secrets, or personal journal records to GitHub.

## Limitations
This is an educational API project, not a mental-health or medical service. AI outputs may be inaccurate and should be reviewed by the user.
