from pydantic import BaseModel


class CourseOut(BaseModel):
    id: int
    name: str
    status: str

    class Config:
        from_attributes = True
