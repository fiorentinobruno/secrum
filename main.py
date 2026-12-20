from fastapi import FastAPI
from classes import SubjectIn, SubjectOut

app = FastAPI()
subjects = {
    "last_id": 0,
    "data": []
}


@app.get("/health")
def health():
    return {"health": "healthy"}

@app.post("/subjects", status_code=201)
def create_subject(subject_in: SubjectIn) -> SubjectOut:
    subject = SubjectOut(**subject_in.model_dump(), id_subj=subjects["last_id"]+1)
    subjects["last_id"] += 1
    subjects["data"].append(subject)
    return subject

@app.get("/subjects")
def read_all_subjects() -> list[SubjectOut]:
    return subjects["data"]
