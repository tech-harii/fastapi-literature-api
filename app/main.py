from fastapi import FastAPI
from app.routers import papers, notes, auth, users

from fastapi.middleware.cors import CORSMiddleware  # CORS

app = FastAPI()

origins = ['*']
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(papers.router)
app.include_router(notes.router)


@app.get("/")
def root():
    return {"TITLE": "LITERATURE REVIEW API"}
