from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel,Field

app=FastAPI(
    title="AI Study Assistant",
    description="A simple API for the AI Study Assistant "
)

#class de base pydantic pour la validation des données de requête
class ChatRequest(BaseModel):
    #msg obigatoire de type str 
    message: str = Field(
        ..., #ma ye9boulch null
        min_length=1, #a9al 7aja un caractere
        max_length=2000 
        )
#reponse model pour la reponse du chat
class ChatResponse(BaseModel):
    answer: str
    model: str

class QuizRequest(BaseModel):
    topic: str = Field(
        ..., 
        min_length=2, 
        max_length=100
    )
    num_questions: int = Field(
        default=3,
        ge=1, #minimum value of 1 question
        le=10
)

class SummrizeRequest(BaseModel):
    text: str = Field(
        ..., 
        min_length=10, 
        max_length=5000
    )
    max_bullets: int = Field(
        default=4,
        ge=1, 
        le=5
    )

@app.post("/summarize")
def summarize(request: SummrizeRequest):
    words = request.text.split()
    return {
        "summary":[
            "this a placeholder summary the real ","ai summary will be connected later "
        ][:request.max_bullets],
        "word_count": len(words),
        "model": "placeholder"          
    }

#endpoint pour gérer les messages de chat
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    cleaned_message = request.message.strip()  
    if not cleaned_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty or whitespace.")
    
    #logique de traitement du message(l"entree doit respecter rules de ChatRequest)
    return {
        "answer": f"you said: {cleaned_message}",
        "model": "placeholder"
    }
@app.post("/quiz")
def generate_quiz(request: QuizRequest):

    questions = []
    for i in range(request.num_questions):
        questions.append({
            "question": f"question {i+1} about {request.topic}",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A"
        })

    return {
        "topic": request.topic,
        "num_questions": request.num_questions,
        "questions": questions,
        "model": "placeholder"
        }

#affiche un message de bienvenue à la racine de l'API sans endpoint spécifique
@app.get("/")
def root():
    return {
        "message":"welcome to the AI Study Assistant!"
    }

@app.get("/health")
def health():
    return {
        "status":"healthy"
    }

@app.get("/about")
def about():
    return {
        "name":"AI Study Assistant",
        "developer":"malek",
        "purpose":"A simple API for the AI Study Assistant"
    }