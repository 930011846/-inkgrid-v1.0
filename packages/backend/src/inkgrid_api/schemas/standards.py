from pydantic import BaseModel


class StandardItem(BaseModel):
    school: str
    source: str


class StandardsResponse(BaseModel):
    standards: list[StandardItem]
    total: int
