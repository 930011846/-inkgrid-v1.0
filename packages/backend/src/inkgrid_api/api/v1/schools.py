from fastapi import APIRouter
from inkengine import get_school_list, load_format_rule
from inkgrid_api.schemas.paper import SchoolItem, SchoolListResponse

router = APIRouter(prefix="/schools", tags=["schools"])

@router.get("", response_model=SchoolListResponse)
async def list_schools():
    schools = []
    for key in get_school_list():
        try:
            rule = load_format_rule(key)
            schools.append(SchoolItem(key=key, name=rule.school, source=rule.source))
        except Exception:
            schools.append(SchoolItem(key=key, name=key, source=""))
    return SchoolListResponse(schools=schools)
