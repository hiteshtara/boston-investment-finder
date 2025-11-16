from fastapi import APIRouter, Query
from app.services.redfin import fetch_redfin
from app.services.scoring import score_property

router = APIRouter()

@router.get("/")
def search_listings(
    city: str = "Boston",
    min_price: int = 0,
    max_price: int = 5000000,
    beds: int = 0,
    baths: int = 0,
):
    data = fetch_redfin(city)
    results = []

    for prop in data:
        prop["score"] = score_property(prop)
        results.append(prop)

    return {"results": results}
