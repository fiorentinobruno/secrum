from pydantic import BaseModel


class SubjectBase(BaseModel):
    name: str
    code: str
    classroom_code: str
    passing_grade: float
    avg_formula: str


class SubjectIn(SubjectBase):
    pass

class SubjectOut(SubjectBase):
    id_subj: int
