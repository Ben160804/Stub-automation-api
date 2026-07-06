from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Task(BaseModel):
    url: str
    action: str


@app.post("/run")
def run(task: Task):
    return {"job_id": "stub"}


@app.get("/status/{job_id}")
def status(job_id: str):
    return {"status": "queued"}


@app.get("/results/{job_id}")
def results(job_id: str):
    return {"result": None}
