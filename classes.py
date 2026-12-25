from pydantic import BaseModel, field_validator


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

class SubjectUpdate(SubjectBase):
    name: str | None = None
    code: str | None = None
    classroom_code: str | None = None
    passing_grade: float | None = None
    avg_formula: str | None = None

    @field_validator("*")
    @classmethod
    def not_null_value(cls, value):
        if value is None:
            raise ValueError("The field can't be null.")
        return value
