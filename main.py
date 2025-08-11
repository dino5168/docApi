from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import shutil

from router.path_router import path_router
from config import settings
# 引入設定物件
print(settings.database_url)


app = FastAPI( title="十方資源科技-文件管理",description="文件管理",version="1.0.0")
ROOT_DIR = Path( settings.document_root)  # 設定資料夾根目錄
# 掛載靜態檔案服務，把 ROOT_DIR 下所有檔案都可直接訪問
app.mount("/images", StaticFiles(directory=ROOT_DIR), name="images")
app.include_router(path_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允許所有來源，正式環境可限定網域
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path(settings.upload_dir)
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/upload")
async def upload_file(files: list[UploadFile] = File(...)):
    saved_files = []
    for file in files:
        file_path = UPLOAD_DIR / file.filename
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_files.append(file.filename)
    return {"status": "success", "files": saved_files}


