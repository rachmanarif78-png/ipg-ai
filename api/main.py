from celery.result import AsyncResult
#from task.celery_app import celery_app
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from pydantic import BaseModel
#Import tasks.celery_tasks as celeryTask
from src.flow_project_ai_mobeng.crews.file_analyzer.file_analyzer import FileAnalyzer
import os
import uuid
from http import HTTPStatus

TEXT_FOLDER = "files_text"

os.makedirs(TEXT_FOLDER, exist_ok=True)

app=FastAPI()

class ResearchInput(BaseModel):
	topic :str

@app.post("/research")
async def research(researchInput:ResearchInput):
	task = celeryTask.research.delay(researchInput.topic)
	return {"task_id":task.id}


@app.post("/txt-analyzer")
async def txt_analyzer(file:UploadFile=File(...)):
    if file.content_type != "text/plain":
        raise HTTPException(status_code=400, detail ="title must be TXT")

    file_extension =os.path.splitext(file.filename)[1] or ".txt"

    unique_name = f"{uuid.uuid4().hex}{file_extension}"
    file_loc = os.path.join(TEXT_FOLDER, unique_name)

    content = await file.read()
    with open(file_loc, "wb") as f:
        f.write(content)
	
