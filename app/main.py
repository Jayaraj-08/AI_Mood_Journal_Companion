from datetime import datetime, timezone
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from pymongo.errors import DuplicateKeyError, PyMongoError
from bson import ObjectId
from app.db import client, users_collection, entries_collection, create_indexes
from app.models import RegisterInput, LoginInput, TokenOutput, EntryInput, EntryOutput
from app.auth import hash_password, verify_password, create_access_token, get_current_user
from app.services import analyze_journal

app = FastAPI(
    title="AI Mood Journal Companion",
    description="A private journal API that returns a gentle AI summary, mood label and reflection question.",
    version="1.0.0"
)

@app.on_event("startup")
def startup():
    try:
        client.admin.command("ping")
        create_indexes()
    except PyMongoError as exc:
        raise RuntimeError("MongoDB is not available. Start MongoDB and try again.") from exc

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/auth/register", status_code=status.HTTP_201_CREATED)
def register(data: RegisterInput):
    user = {
        "email": data.email.lower(),
        "password_hash": hash_password(data.password),
        "created_at": datetime.now(timezone.utc)
    }
    try:
        result = users_collection.insert_one(user)
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Email is already registered")
    return {"message": "Account created successfully", "user_id": str(result.inserted_id)}

@app.post("/auth/login", response_model=TokenOutput)
def login(data: LoginInput):
    user = users_collection.find_one({"email": data.email.lower()})
    if not user or not verify_password(data.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return {"access_token": create_access_token(str(user["_id"])), "token_type": "bearer"}


@app.post("/auth/token", response_model=TokenOutput)
def swagger_login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users_collection.find_one({"email": form_data.username.lower()})
    if not user or not verify_password(form_data.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return {
        "access_token": create_access_token(str(user["_id"])),
        "token_type": "bearer"
    }


def format_entry(doc) -> dict:
    return {
        "id": str(doc["_id"]),
        "title": doc["title"],
        "entry_text": doc["entry_text"],
        "mood_label": doc["mood_label"],
        "short_summary": doc["short_summary"],
        "reflection_question": doc["reflection_question"],
        "encouragement": doc["encouragement"],
        "created_at": doc["created_at"].isoformat()
    }

@app.post("/entries", response_model=EntryOutput, status_code=status.HTTP_201_CREATED)
async def create_entry(data: EntryInput, user=Depends(get_current_user)):
    try:
        ai_result = await analyze_journal(data.entry_text)
    except RuntimeError as exc:
        print("AI ERROR:", repr(exc))
        print("AI CAUSE:", repr(exc.__cause__))
        raise HTTPException(
            status_code=502,
            detail="Local AI is unavailable. Start Ollama and check the model."
        )

    doc = {
        "user_id": str(user["_id"]),
        "title": data.title,
        "entry_text": data.entry_text,
        **ai_result.model_dump(),
        "created_at": datetime.now(timezone.utc)
    }

    result = entries_collection.insert_one(doc)
    doc["_id"] = result.inserted_id
    return format_entry(doc)


@app.get("/entries", response_model=list[EntryOutput])
def list_entries(user=Depends(get_current_user)):
    docs = entries_collection.find({"user_id": str(user["_id"])}).sort("created_at", -1)
    return [format_entry(doc) for doc in docs]

@app.get("/entries/{entry_id}", response_model=EntryOutput)
def get_entry(entry_id: str, user=Depends(get_current_user)):
    if not ObjectId.is_valid(entry_id):
        raise HTTPException(status_code=404, detail="Journal entry not found")
    doc = entries_collection.find_one({
        "_id": ObjectId(entry_id),
        "user_id": str(user["_id"])
    })
    if not doc:
        raise HTTPException(status_code=404, detail="Journal entry not found")
    return format_entry(doc)