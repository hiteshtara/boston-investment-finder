from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, listings

app = FastAPI(title="Boston Investment Finder API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(listings.router, prefix="/listings", tags=["Listings"])

@app.get("/")
def health():
    return {"status": "ok"}
