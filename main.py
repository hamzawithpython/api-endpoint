from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {
        "message": "Welcome to my first API endpoint 🚀",
        "project": "api-endpoint"
    }


@app.get("/whoami")
def whoami():
    return {
        "name": "Hamza Asif",
        "role": "AI Backend Engineering Intern @ FlyRank",
        "stack": ["Python", "FastAPI"],
        "contact": "hamza.asif@10x.ai",
        "fun_fact": "Every expert was once a beginner who refused to quit."
    }