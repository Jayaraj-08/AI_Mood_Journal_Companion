import json
import httpx
from app.config import settings
from app.models import AIJournalResult

async def analyze_journal(entry_text: str) -> AIJournalResult:
    prompt = f"""
You are a gentle journal reflection assistant, not a therapist.
Use ONLY the journal text below. Do not diagnose or give medical advice.
Return valid JSON only with exactly these keys:
mood_label, short_summary, reflection_question, encouragement.
Keep the mood label neutral and concise. Keep the summary short.
Journal text:
{entry_text}
"""
    payload = {
        "model": settings.ollama_model,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }
    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(settings.ollama_url, json=payload)
            response.raise_for_status()
        outer = response.json()
        raw = outer.get("response", "")
        data = json.loads(raw)
        return AIJournalResult.model_validate(data)
    except (httpx.HTTPError, ValueError, KeyError) as exc:
        raise RuntimeError("Could not get a valid response from local Ollama") from exc
