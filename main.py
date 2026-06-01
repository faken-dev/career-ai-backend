from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "CareerScope Ai backend is running"}

@app.get("/jobs")
def get_jobs():
    return [
        {
            "title" : "Software Engineer",
            "company" : "Tech Company",
            "location" : "HCM, Vietnam",
            "salary" : "1000-1500 USD",
            "skills" : ["Python", "JavaScript", "SQL"],
            "description" : "We are looking for a Software Engineer to join our team. You will be responsible for developing and maintaining our web applications."
        }
    ]