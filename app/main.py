from fastapi import FastAPI
from pydantic import BaseModel

from app.agents.graph import compiled_graph


class Topic(BaseModel):
    name: str


app = FastAPI()


@app.get("/health")
async def check_health():
    return {"status": "running"}


@app.post("/plan")
async def make_plan(topic: Topic):
    result = compiled_graph.invoke({"question": topic.name})
    return {"plan": result["plan"]}
