from fastapi import FastAPI, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import os
import shutil
import uuid

from transcode import transcode_video

app = FastAPI(title="RamedoX Prototype")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Serve uploaded and  transcoded files.
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")

# In-memory video store.
videos = {}


@app.post("/upload")
async def upload_video(file: UploadFile = File(...)):
    video_id = str(uuid.uuid4())[:8]
    original_path = os.path.join(UPLOAD_DIR, f"{video_id}_{file.filename}")

    # Save original.
    with open(original_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Transcode.
    outputs = transcode_video(original_path, UPLOAD_DIR)

    # Store metadata here .
    videos[video_id] = {
        "id": video_id,
        "filename": file.filename,
        "original": f"/uploads/{os.path.basename(original_path)}",
        "qualities": {
            q: f"/uploads/{os.path.basename(p)}" for q, p in outputs.items()
        },
    }

    return videos[video_id]


@app.get("/videos")
async def list_videos():
    return list(videos.values())


@app.get("/videos/{video_id}")
async def get_video(video_id: str):
    return videos.get(video_id, {"error": "not found"})