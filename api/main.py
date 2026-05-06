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
EXCEL_FOLDER = "files_excel"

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

@app.post("/txt-analyzer")
async def txt_analyzer(file:UploadFile=File(...)):
    if file.content_type != "aplication/vnd.openxmlformats-officedocument.spreedsheetml":
        raise HTTPException(status_code=400, detail ="title must be TXT")

    file_extension =os.path.splitext(file.filename)[1] or ".txt"

    unique_name = f"{uuid.uuid4().hex}{file_extension}"
    file_loc = os.path.join(TEXT_FOLDER, unique_name)

    content = await file.read()
    with open(file_loc, "wb") as f:
        f.write(content)
	
@app.post("/predict_tool")
async def txt_analyzer(file:UploadFile=File(...)):
    # if file.content_type != "text/plain":
    #     raise HTTPException(status_code=400, detail ="title must be TXT")

    # file_extension =os.path.splitext(file.filename)[1] or ".txt"

      # validasi extension
    allowed_extensions = [".xlsx", ".xls"]
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="File must be Excel (.xlsx or .xls)"
        )

    # optional: validasi content-type (tambahan keamanan)
    allowed_content_types = [
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",  # .xlsx
        "application/vnd.ms-excel"  # .xls
    ]

    if file.content_type not in allowed_content_types:
        raise HTTPException(
            status_code=400,
            detail="Invalid content type for Excel file"
        )


    unique_name = f"{uuid.uuid4().hex}{file_extension}"
    file_loc = os.path.join(EXCEL_FOLDER, unique_name)

    content = await file.read()
    with open(file_loc, "wb") as f:
        f.write(content)

    task = celeryTask.predict_excel.delay(file_loc)

    return {
        "status": "processing",
        "task_id": task.id,
        "file_loc": file_loc
    }

