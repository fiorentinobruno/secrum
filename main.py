from fastapi import FastAPI, HTTPException
from classes import SubjectIn, SubjectOut, SubjectUpdate

app = FastAPI()
subjects = {
    "last_id": 0,
    "data": {}
}

def find_subject(id_subj: int, subjects_dict: dict[int, SubjectOut]) -> SubjectOut:
    subject = subjects_dict.get(id_subj)
    if subject is None:
        raise HTTPException(status_code=404, detail="Subject not found")
    return subject


@app.get("/health")
def health():
    return {"health": "healthy"}

@app.post("/subjects", status_code=201)
def create_subject(subject_in: SubjectIn) -> SubjectOut:
    id_subj = subjects["last_id"]+1
    subject = SubjectOut(**subject_in.model_dump(), id_subj=subjects["last_id"]+1)
    subjects["last_id"] += 1
    subjects["data"][id_subj] = subject
    return subject

@app.get("/subjects")
def read_all_subjects() -> list[SubjectOut]:
    return list(subjects["data"].values())

@app.get("/subjects/{id_subj}")
def read_subject(id_subj: int) -> SubjectOut:
    return find_subject(id_subj, subjects["data"])

@app.patch("/subjects/{id_subj}", status_code=204)
def update_subject(id_subj: int, subject_update: SubjectUpdate):
    subject_original = find_subject(id_subj, subjects["data"])
    subject_to_update = subject_update.model_dump(exclude_unset=True)
    subject_updated = subject_original.model_copy(update=subject_to_update)
    subjects["data"][id_subj] = SubjectOut(**subject_updated.model_dump())

@app.delete("/subjects/{id_subj}", status_code=204)
def delete_subject(id_subj: int):
    find_subject(id_subj, subjects["data"])
    del subjects["data"][id_subj]

 