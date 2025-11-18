from fastapi import FastAPI 
from models import Developer, Project

app = FastAPI

@app.post("/developers/")
def create_Developer(developer: Developer):
    return {"message": "Developer created succesfully","developer":developer}
    
@app.post("/projects/")
def create_Developer(project: project):
    return {"message": "Project created succesfully","project":project}
    
@app.post("/projects/")
def get_projects():
    sample_project = Project(
        title="Sample Project",
        description="This is a sample project",
        languages=["Python", "FastAPI"],
        lead_developer=Developer(name="Alice", exerience=5)
    )
    return {"projects": [sample_project]}