from fastapi import FastAPI
from pydantic import BaseModel


class DiscoverRequest(BaseModel):
	ip_range: str  # Ex: "192.168.1.0/24"


app = FastAPI(title="Your API", version="0.1.0")


@app.post("/api/v1/discover")
def start_discovery(request: DiscoverRequest):
	# Lógica principal virá aqui (ex.: enfileirar tarefa, disparar worker, etc.)
	return {
		"status": "success",
		"message": f"Discovery started for range: {request.ip_range}",
	}


@app.get("/")
def read_root():
	return {"message": "API is running"}

