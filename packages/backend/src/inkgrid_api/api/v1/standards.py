from fastapi import APIRouter
from ...core.deps import get_available_standards
from ...schemas.standards import StandardsResponse, StandardItem

router = APIRouter()


@router.get("/standards", response_model=StandardsResponse)
async def list_standards():
    rules = get_available_standards()
    items = [StandardItem(school=r.school, source=r.source) for r in rules]
    return StandardsResponse(standards=items, total=len(items))
