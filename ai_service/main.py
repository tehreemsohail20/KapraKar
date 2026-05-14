from fastapi import FastAPI
from pydantic import BaseModel

from services.recommendation_engine import get_recommendations


app = FastAPI()


class RecommendationRequest(BaseModel):
    occasion: str
    season: str
    fabric: str
    color: str


@app.get("/")
def home():

    return {
        "message": "KapraKar AI Service Running"
    }


@app.post("/recommend")
def recommend_style(data: RecommendationRequest):

    recommendations = get_recommendations(
        occasion=data.occasion,
        season=data.season,
        fabric=data.fabric,
        color=data.color,
    )

    if not recommendations:

        return []

    return recommendations