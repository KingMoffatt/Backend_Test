import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Azure Test API")

# Add CORS middleware to allow the mobile app to talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from pydantic import BaseModel

class UserMessage(BaseModel):
    content: str

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI on Azure!"}

@app.post("/message")
async def receive_message(msg: UserMessage):
    return {"response": f"Backend received: {msg.content}"}

@app.get("/health")
async def health():
    return {"status": "healthy", "TEST_ENV": os.getenv("TEST_ENV", "not set")}
