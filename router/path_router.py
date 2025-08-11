
from pathlib import Path as PathlibPath
from typing import Dict

from fastapi import APIRouter, Query
from fastapi.responses import FileResponse, HTMLResponse, PlainTextResponse

ROOT_DIR = PathlibPath("D:/UNITEK_DOC")  # 設定資料夾根目錄
ALLOWED_EXTENSIONS = {".md", ".html"}

path_router = APIRouter(prefix="/path", tags=["path"])


def scan_directory(path: PathlibPath) -> Dict:
    node = {
        "name": path.name,
        "type": "folder" if path.is_dir() else "file",
        "path": str(path.relative_to(ROOT_DIR)).replace("\\", "/")  # 新增相對路徑，適合用於API
    }
    if path.is_dir():
        children = [
            scan_directory(child)
            for child in sorted(path.iterdir())
            if not child.name.startswith(".")
        ]
        node["children"] = children
    return node

@path_router.get("/filestree")
def get_filesystem_tree():
    return scan_directory(ROOT_DIR)

@path_router.get("/file-content")
def get_file_content(path: str = Query(...)):
    file_path = ROOT_DIR / PathlibPath(path)
    if not file_path.exists() or not file_path.is_file():
        return HTMLResponse("檔案不存在", status_code=404)

    suffix = file_path.suffix.lower()
    if suffix in {".md", ".html"}:
        content = file_path.read_text(encoding="utf-8")
        return HTMLResponse(content)
    elif suffix == ".pdf":
        return FileResponse(path=file_path, media_type="application/pdf")
    else:
        return HTMLResponse("只允許讀取 Markdown、HTML 或 PDF 檔案", status_code=400)
# @path_router.get("/file-content", response_class=PlainTextResponse)
# def get_file_content(path: str = Query(...)):
#     file_path = ROOT_DIR / PathlibPath(path)
#     if not file_path.exists() or not file_path.is_file():
#         return PlainTextResponse("檔案不存在", status_code=404)

#     if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
#         return PlainTextResponse("只允許讀取 Markdown 或 HTML 檔案", status_code=400)

#     content = file_path.read_text(encoding="utf-8")
#     return PlainTextResponse(content)