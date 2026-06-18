import uuid
import aiofiles
from fastapi import APIRouter, UploadFile, File, Form
from ...core.config import settings
from ...schemas.upload import UploadResponse

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_paper(
    file: UploadFile = File(...),
    standard: str = Form("国标默认"),
):
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    task_id = uuid.uuid4().hex[:12]
    filename = f"{task_id}_{file.filename}"
    filepath = settings.upload_dir / filename

    async with aiofiles.open(filepath, "wb") as f:
        content = await file.read()
        await f.write(content)

    return UploadResponse(
        task_id=task_id,
        filename=file.filename,
        file_size=len(content),
        standard=standard,
    )
