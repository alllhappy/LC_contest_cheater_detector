import os
from datetime import datetime, timezone
from typing import Optional
 
from pymongo import ASCENDING, DESCENDING, MongoClient, UpdateOne

MONGO_URI = "mongodb://localhost:27017"
MONGO_DB ="cheater_detection"

_client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
_db = _client[MONGO_DB]
predictions = _db["predictions"]

FEATURE_NAMES = [
    "rank", "user_slug", "score", "CurrConSolved", "FinishTimeStamp",
    "Q1TimeStamp", "Q2TimeStamp", "Q3TimeStamp", "Q4TimeStamp",
    "Q1FailCnt", "Q2FailCnt", "Q3FailCnt", "Q4FailCnt",
    "UserName", "CountryName", "RankingP", "PostViewCnt", "Reputation",
    "TotalQsAcc", "TotalQsSub", "EasyQsAcc", "EasyQsSub", "MedQsAcc", "MedQsSub",
    "HardQsAcc", "HardQsSub", "ContestCnt", "CurrRating", "GlobalRank",
    "topPercentage", "ContestHistory",
]

def init_db() -> None:
    """Create indexes (idempotent). Call once at app startup."""
    predictions.create_index(
        [("contest_type", ASCENDING), ("contest", ASCENDING), ("rank", ASCENDING)],
        unique=True,
        name="uniq_contest_rank",
    )
    predictions.create_index("user_slug")
    predictions.create_index("result.label")


def build_document(contest_type: str, contest: int, rank: int,
                   data: list, result: dict, model_version: str = "v1") -> dict:
    """
    data   : raw feature list from fetch.getUserDetails (ContestHistory is last)
    result : dict returned by test.predict_user (ModelOutput fields)
    zip() is a Python built-in function that pairs corresponding elements from two iterables (such as lists or tuples).
    """
    features = dict(zip(FEATURE_NAMES, data)) 
    features.pop("ContestHistory", None) #long string not needed
 
    return {
        "contest_type": contest_type,
        "contest": contest,
        "rank": rank,
        "user_slug": features["user_slug"],
        "features": features,
        "result": result,
        "model_version": model_version,
        "predicted_at": datetime.now(timezone.utc),
    }

#Create , Update
def save_prediction(doc: dict) -> None:
    key = {
    "contest_type": doc["contest_type"],
    "contest": doc["contest"],
    "rank": doc["rank"]
    }
    predictions.update_one(key, {"$set": doc}, upsert=True) #upsert-> means existing record for this key will be updated


# Read
def get_prediction(contest_type: str, contest: int, rank: int) -> Optional[dict]:
    return predictions.find_one(
        {"contest_type": contest_type, "contest": contest, "rank": rank},
        {"_id": 0},#project, _id is excluded
    )

def get_user_history(user_slug: str) -> list[dict]:
    """All stored predictions for one user across contests."""
    cur = predictions.find({"user_slug": user_slug}, {"_id": 0}).sort("predicted_at", DESCENDING)
    return list(cur)

def list_predictions(contest_type: str, contest: int, label: Optional[str] = None,
                     skip: int = 0, limit: int = 50) -> list[dict]:
    query = {"contest_type": contest_type, "contest": contest}
    if label:
        query["result.label"] = label
    cur = (predictions.find(query, {"_id": 0})
           .sort("rank", ASCENDING).skip(skip).limit(limit))
    return list(cur)
 