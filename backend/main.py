import os
import json
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq
from fastapi.middleware.cors import CORSMiddleware

# 1. Setup
load_dotenv()
client = Groq(api_key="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") 

app = FastAPI(title="Nyaya Mitra Legal Literacy API")

# 2. Configure CORS 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Data Models
class LegalQuery(BaseModel):
    text: str
    language: str = "English"

class RightsQuery(BaseModel):
    category: str = "Fundamental Rights"
    language: str = "English"  # ADDED: This rectifies the attribute error

class UserRegister(BaseModel):
    name: str
    email: str
    password: str

class UserTask(BaseModel):
    email: str
    query: str
    language: str

class HistoryRequest(BaseModel):
    email: str

# 4. Helper to load/save user data
def get_db():
    try:
        if os.path.exists("db.json"):
            with open("db.json", "r") as f:
                return json.load(f)
        return {"users": {}, "tasks": {}}
    except:
        return {"users": {}, "tasks": {}}

def save_db(data):
    with open("db.json", "w") as f:
        json.dump(data, f, indent=4)

# 5. Core AI Logic: Simplify Jargon
# 5. Core AI Logic: Simplify Jargon (Restricted to Legal Content Only)
@app.post("/simplify")
async def simplify_legal_language(query: LegalQuery):
    try:
        # UPDATED SYSTEM PROMPT: Strictly restricts content to legal domain
        system_prompt = f"""
        Role: You are a strict Legal Literacy Assistant for common citizens.
        
        STRICT GUIDELINE: You must ONLY provide information and simplification regarding legal rights, laws, and legal jargon.
        
        If the user asks about anything unrelated to the law (such as colleges, technology, general knowledge, or personal advice), 
        you must strictly respond with: "I'm sorry, I cannot provide information about this. My expertise is limited to legal rights and legal literacy only."
        
        Strict Requirement: Respond EXCLUSIVELY in {query.language}.
        FORMAT: NO hashtags (#), asterisks (*), or bolding symbols (**). Use CAPITAL LETTERS for headings.
        """
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query.text}
            ]
        )
        return {"status": "success", "simplified": response.choices[0].message.content, "language": query.language}
    except Exception as e:
        return {"status": "error", "simplified": f"AI Error: {str(e)}"}

# 6. Dynamic Rights Generator
@app.post("/get_rights")
async def get_legal_rights(query: RightsQuery):
    try:
        system_prompt = f"""
        Role: Indian Constitutional Law Expert.
        Goal: List 10 major legal rights related to: {query.category}.
        Strict Requirement: Respond EXCLUSIVELY in {query.language}.
        STRICT FORMATTING RULE: Start every item with 'TITLE:' then 'DESCRIPTION:'.
        RULES: No markdown (#, *). Plain text only.
        """
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt}
            ]
        )
        return {"status": "success", "rights_text": response.choices[0].message.content}
    except Exception as e:
        return {"status": "error", "rights_text": f"Error: {str(e)}"}

# 7. User Registration
@app.post("/register")
async def register(user: UserRegister):
    db = get_db()
    if user.email in db["users"]:
        return {"status": "error", "message": "Email already registered"}
    
    # Save the user data
    db["users"][user.email] = {"name": user.name, "password": user.password}
    save_db(db)
    
    # SUCCESS: Return both status AND name so the frontend can save it
    return {"status": "success", "name": user.name, "email": user.email}

# 8. Save Task
@app.post("/save_task")
async def save_task(task: UserTask):
    db = get_db()
    if "tasks" not in db: db["tasks"] = {}
    if task.email not in db["tasks"]: db["tasks"][task.email] = []
    db["tasks"][task.email].append({"query": task.query, "lang": task.language, "time": "Just now"})
    save_db(db)
    return {"status": "success"}

# 9. Clear History
@app.post("/clear_history")
async def clear_history(req: HistoryRequest):
    db = get_db()
    if req.email in db.get("tasks", {}):
        db["tasks"][req.email] = []
        save_db(db)
        return {"status": "success", "message": "History cleared"}
    return {"status": "error", "message": "No history found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)