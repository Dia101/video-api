from fastapi import FastAPI
from app.config import engine, Base
from app.routes import router as videos_router

app = FastAPI(title="Video DB API")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(videos_router)


@app.get("/")
def root():
    return {"status": "ok"}
