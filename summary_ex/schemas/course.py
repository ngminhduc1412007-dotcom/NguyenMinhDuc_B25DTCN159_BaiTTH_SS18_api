from pydantic import BaseModel

class CourseResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True