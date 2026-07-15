from pydantic import BaseModel


class StudentOut(BaseModel):
    id: int
    full_name: str
    status: str
    department_id: int

    class Config:
        from_attributes = True
