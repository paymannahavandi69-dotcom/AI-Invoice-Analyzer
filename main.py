import shutil
import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from celery.result import AsyncResult
from app.celery_app import celery_app, run_crew_task
from app.security import is_safe
from app.pricing import init_db, get_pending_prices, approve_price
from app.voice import generate_audio

app = FastAPI(title="AI Invoice System")

if not os.path.exists("uploads"):
    os.makedirs("uploads")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

init_db()

class CrewRequest(BaseModel):
    image_url: str
    question: str
    generate_audio: bool = False

@app.post("/run")
def start_crew(request: CrewRequest):
    safe, msg = is_safe(request.question)
    if not safe:
        raise HTTPException(status_code=400, detail=msg)
    task = run_crew_task.delay(request.image_url, request.question)
    return {"task_id": task.id, "status": "queued"}

@app.get("/status/{task_id}")
def get_status(task_id: str, generate_audio: bool = False):
    task_result = AsyncResult(task_id, app=celery_app)
    response = {"task_id": task_id, "status": task_result.status}
    if task_result.status == "SUCCESS":
        result = task_result.result
        response["result"] = result
        if generate_audio and isinstance(result, str):
            audio_file = generate_audio(result)
            response["audio_file"] = audio_file
    elif task_result.status == "FAILURE":
        response["error"] = str(task_result.info)
    return response

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):
    file_path = os.path.join("uploads", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return {"image_url": f"http://127.0.0.1:8000/uploads/{file.filename}"}

@app.get("/pending-prices")
def pending_prices():
    return {"prices": get_pending_prices()}

@app.post("/approve-price/{price_id}")
def approve(price_id: int):
    approve_price(price_id)
    return {"status": "approved"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
