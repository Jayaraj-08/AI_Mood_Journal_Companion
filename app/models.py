from pydantic import BaseModel, EmailStr, Field

class RegisterInput(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class LoginInput(BaseModel):
    email: EmailStr
    password: str

class TokenOutput(BaseModel):
    access_token: str
    token_type: str = "bearer"

class EntryInput(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    entry_text: str = Field(min_length=30, max_length=3000)

class AIJournalResult(BaseModel):
    mood_label: str
    short_summary: str
    reflection_question: str = "What is one small thing you can do next?"
    encouragement: str

class EntryOutput(BaseModel):
    id: str
    title: str
    entry_text: str
    mood_label: str
    short_summary: str
    reflection_question: str
    encouragement: str
    created_at: str
