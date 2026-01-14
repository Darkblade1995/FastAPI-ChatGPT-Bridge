from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

class ChatIn(BaseModel):
    message: str

class ChatOut(BaseModel):
    reply: str



@app.post("/chat", response_model=ChatOut)
def chat(body: ChatIn):
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": body.message}],
    )
    return ChatOut(reply=resp.choices[0].message.content)