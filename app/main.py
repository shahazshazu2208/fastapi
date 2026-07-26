from fastapi import FastAPI
from . import models
from .database import engine
from .routers import post, user, auth, vote
import logging
from fastapi.middleware.cors import CORSMiddleware


models.Base.metadata.create_all(bind=engine)

logging.basicConfig(level=logging.DEBUG)
app = FastAPI(debug=True)

orgins = ["https://www.google.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=orgins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def log_exceptions(request, call_next):
    try:
        return await call_next(request)
    except Exception:
        logging.exception("Unhandled exception during request")
        raise


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}





