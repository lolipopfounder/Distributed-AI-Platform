from fastapi import FastAPI
import requests

app = FastAPI()

LLM_URL = "http://localhost:8080/v1/chat/completions"

@app.post("/chat")
def chat(payload: dict):
	response = requests.post(LLM_URL, json=payload)
	return response.json()
