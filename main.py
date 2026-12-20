from fastapi import FastAPI, HTTPException
from classes import SubjectIn, SubjectOut

app = FastAPI()
subjects = {
    "last_id": 0,
    "data": []
}

def find_subject(id_subj: int, subjects_list: list[SubjectOut]) -> SubjectOut:
    for subject in subjects_list:
        if subject.id_subj == id_subj:
            return subject
    raise HTTPException(status_code=404, detail="Subject not found")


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

@app.get("/subjects/{id_subj}")
def read_subject(id_subj: int) -> SubjectOut:
    for subject in subjects["data"]:
        if subject.id_subj == id_subj:
            return subject
    raise HTTPException(status_code=404, detail="Subject id not found")
