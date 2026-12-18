import os
import json
import sqlite3
import wave
import uuid
import requests
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from piper.voice import PiperVoice

app = FastAPI()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "llama3.2:3b")
DB_PATH = "/app/data/lessons.db"
AUDIO_DIR = "/app/data/audio"
VOICE_PATH = "/app/voices/en_US-lessac-medium.onnx"

os.makedirs(AUDIO_DIR, exist_ok=True)
voice = PiperVoice.load(VOICE_PATH)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS lessons (
            id TEXT PRIMARY KEY,
            topic TEXT,
            specifics TEXT,
            method TEXT,
            content_json TEXT,
            audio_file TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()

class ScopeRequest(BaseModel):
    topic: str

class LessonRequest(BaseModel):
    topic: str
    specifics: str
    method: str

class AskRequest(BaseModel):
    lesson_id: str
    question: str

def query_ollama(prompt: str, json_mode: bool = True, num_predict: int = 3500) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "num_predict": num_predict,
            "num_ctx": 8192,
            "temperature": 0.65
        }
    }
    if json_mode:
        payload["format"] = "json"
    try:
        res = requests.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=300)
        res.raise_for_status()
        return res.json()["response"]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama error: {str(e)}")

def flatten_value(val) -> str:
    if isinstance(val, str):
        return val.strip()
    if isinstance(val, list):
        return "\n".join(flatten_value(v) for v in val if v)
    if isinstance(val, dict):
        parts = []
        for k, v in val.items():
            sub = flatten_value(v)
            if sub:
                parts.append(f"{k.replace('_', ' ').title()}: {sub}")
        return "\n".join(parts)
    return str(val).strip() if val is not None else ""

def extract_sections(lesson_data: dict) -> list:
    sections = []
    skip_keys = {"title", "mermaid_diagram", "mermaid", "diagram", "follow_ups", "follow_up_lessons", "followup", "quiz", "major_points", "starter_qa", "qa"}

    # Check common array keys first
    for key in ("sections", "exercises", "steps", "lessons", "parts", "modules", "content"):
        raw_list = lesson_data.get(key)
        if isinstance(raw_list, list) and len(raw_list) > 0:
            for idx, item in enumerate(raw_list):
                if isinstance(item, dict):
                    heading = ""
                    for hk in ("heading", "title", "name", "exercise", "step", "topic"):
                        if item.get(hk):
                            heading = str(item[hk]).strip()
                            break
                    if not heading:
                        heading = f"Part {idx + 1}"

                    body = ""
                    for bk in ("body", "content", "text", "description", "instructions", "explanation", "details"):
                        if item.get(bk):
                            body = flatten_value(item[bk])
                            break
                    if not body:
                        extras = [
                            f"{k.replace('_', ' ').title()}: {flatten_value(v)}"
                            for k, v in item.items()
                            if k not in ("heading", "title", "name", "exercise", "step", "topic") and v
                        ]
                        body = "\n".join(extras)

                    if heading or body:
                        sections.append({"heading": heading, "body": body})
                elif isinstance(item, str) and item.strip():
                    sections.append({"heading": f"Part {idx + 1}", "body": item.strip()})
            if sections:
                break

    # Fallback: check any other list of dicts or long string fields
    if not sections:
        for k, v in lesson_data.items():
            if k in skip_keys:
                continue
            if isinstance(v, list) and v and isinstance(v[0], dict):
                for idx, item in enumerate(v):
                    heading = flatten_value(item.get("heading") or item.get("title") or item.get("name") or f"Part {idx + 1}")
                    body = flatten_value({ik: iv for ik, iv in item.items() if ik not in ("heading", "title", "name")})
                    sections.append({"heading": heading, "body": body})
            elif isinstance(v, str) and len(v.strip()) > 30:
                sections.append({"heading": k.replace("_", " ").title(), "body": v.strip()})

    return sections

@app.get("/")
def serve_ui():
    return FileResponse("/app/app/static/index.html")

app.mount("/audio", StaticFiles(directory=AUDIO_DIR), name="audio")

@app.post("/api/scope")
def get_scope_questions(req: ScopeRequest):
    prompt = f"""
    A user wants to learn about: "{req.topic}".
    Generate 3 brief clarifying questions to narrow down what specific angle they want to learn, 
    AND provide 4 concrete suggested sub-topics in case they are not sure what to pick.
    Use simple, everyday language.
    Return strictly valid JSON with keys "questions" (array of 3 strings) and "suggestions" (array of 4 strings).
    """
    raw = query_ollama(prompt, json_mode=True, num_predict=600)
    return json.loads(raw)

@app.post("/api/generate-lesson")
def generate_lesson(req: LessonRequest):
    if req.method == "quiz":
        method_instruction = 'Include a "quiz" array of 4 objects, each with "question" (string), "options" (array of 4 strings), "answer_index" (integer 0-3), and "explanation" (string).'
    elif req.method == "summary":
        method_instruction = 'Include a "major_points" array of 5 to 7 concise takeaway strings.'
    else:
        method_instruction = 'Include a "starter_qa" array of 3 objects, each with "q" (string) and "a" (string).'

    prompt = f"""
    You are an expert teacher creating a 5-to-10 minute micro-lesson on "{req.topic}" specifically focused on "{req.specifics}".
    Write in simple, clear, everyday language.

    CRITICAL INSTRUCTIONS:
    1. Populate the "sections" array with 5 to 6 rich, complete sections covering every single step, exercise, or concept requested.
    2. EVERY object inside "sections" MUST have BOTH a non-empty "heading" string AND a thorough "body" string (120 to 200 words each) containing step-by-step instructions, clear examples, or practical tips. Never leave "body" empty!
    3. Do NOT use placeholder text like "First Exercise or Concept" or "Detailed explanation...". Write the real, complete educational content.
    4. Include "mermaid_diagram": a valid Mermaid flowchart string starting with "flowchart TD" and 4 to 5 quoted nodes (e.g. flowchart TD\\n  A[\\"Prepare\\"] --> B[\\"Execute\\"]).
    5. Include "follow_ups": an array of 3 suggested next lesson topics.
    6. {method_instruction}

    Return strictly valid JSON with top-level keys: "title", "sections", "mermaid_diagram", "follow_ups", "quiz", "major_points", "starter_qa".
    """
    raw = query_ollama(prompt, json_mode=True, num_predict=3500)
    lesson_data = json.loads(raw)
    lesson_data["sections"] = extract_sections(lesson_data)

    # Retry once if the model returned empty section bodies
    non_empty_bodies = [s for s in lesson_data["sections"] if len(s.get("body", "")) > 40]
    if len(non_empty_bodies) < 2:
        raw_retry = query_ollama(prompt, json_mode=True, num_predict=3500)
        retry_data = json.loads(raw_retry)
        retry_sections = extract_sections(retry_data)
        if len([s for s in retry_sections if len(s.get("body", "")) > 40]) > len(non_empty_bodies):
            lesson_data = retry_data
            lesson_data["sections"] = retry_sections

    lesson_id = str(uuid.uuid4())[:8]
    audio_filename = f"{lesson_id}.wav"
    audio_path = os.path.join(AUDIO_DIR, audio_filename)

    full_speech_text = f"{lesson_data.get('title', req.topic)}. "
    for sec in lesson_data["sections"]:
        full_speech_text += f"{sec['heading']}. {sec['body']} "

    with wave.open(audio_path, "wb") as wav_file:
        voice.synthesize(full_speech_text, wav_file)

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "INSERT INTO lessons (id, topic, specifics, method, content_json, audio_file) VALUES (?, ?, ?, ?, ?, ?)",
        (lesson_id, req.topic, req.specifics, req.method, json.dumps(lesson_data), f"/audio/{audio_filename}")
    )
    conn.commit()
    conn.close()

    return {"id": lesson_id, "audio_url": f"/audio/{audio_filename}", "data": lesson_data}

@app.post("/api/ask")
def ask_question(req: AskRequest):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT content_json FROM lessons WHERE id = ?", (req.lesson_id,))
    row = c.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Lesson not found")

    lesson_context = row[0]
    prompt = f"""
    Based on this lesson context: {lesson_context}
    Answer the student's follow-up question clearly in 3-5 simple sentences: "{req.question}"
    Return strictly JSON: {{"answer": "Your clear answer here"}}
    """
    raw = query_ollama(prompt, json_mode=True, num_predict=600)
    return json.loads(raw)

@app.get("/api/history")
def get_history():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, topic, specifics, method, created_at FROM lessons ORDER BY created_at DESC")
    rows = c.fetchall()
    conn.close()
    return [{"id": r[0], "topic": r[1], "specifics": r[2], "method": r[3], "date": r[4]} for r in rows]

@app.get("/api/lesson/{lesson_id}")
def get_lesson(lesson_id: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT id, topic, specifics, method, content_json, audio_file FROM lessons WHERE id = ?", (lesson_id,))
    r = c.fetchone()
    conn.close()
    if not r:
        raise HTTPException(status_code=404, detail="Lesson not found")
    data = json.loads(r[4])
    data["sections"] = extract_sections(data)
    return {
        "id": r[0],
        "topic": r[1],
        "specifics": r[2],
        "method": r[3],
        "data": data,
        "audio_url": r[5]
    }

@app.delete("/api/lesson/{lesson_id}")
def delete_lesson(lesson_id: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT audio_file FROM lessons WHERE id = ?", (lesson_id,))
    row = c.fetchone()
    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Lesson not found")

    audio_url = row[0]
    c.execute("DELETE FROM lessons WHERE id = ?", (lesson_id,))
    conn.commit()
    conn.close()

    if audio_url:
        audio_path = os.path.join(AUDIO_DIR, os.path.basename(audio_url))
        if os.path.exists(audio_path):
            try:
                os.remove(audio_path)
            except OSError:
                pass

    return {"status": "deleted", "id": lesson_id}


