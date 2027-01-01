from fastapi import FastAPI
from pydantic import BaseModel,Field

app=FastAPI(
    title="AI Study Assistant",
    description="A simple API for the AI Study Assistant "
)

#class de base pydantic pour la validation des données de requête
class ChatRequest(BaseModel):
    #msg obigatoire de type str 
    message: str = Field(
        ..., #ma ye9oulch null
        min_length=1, #a9al 7aja un caractere
        max_length=2000 
        )
#reponse model pour la reponse du chat
class ChatResponse(BaseModel):
    answer: str
    model: str

#endpoint pour gérer les messages de chat
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    #logique de traitement du message(l"entree doit respecter rules de ChatRequest)
    return {
        "answer": f"you said: {request.message}",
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