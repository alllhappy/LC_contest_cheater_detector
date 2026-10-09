from pydantic import BaseModel,Field
from typing import List,Dict, Optional,Any,Literal


class ModelInput(BaseModel):
    rank: int
    user_slug : str
    score : int
    CurrConSolved : int
    FinishTimeStamp : int
    Q1TimeStamp: int
    Q2TimeStamp : int
    Q3TimeStamp : int
    Q4TimeStamp : int
    Q1FailCnt : int
    Q2FailCnt : int 
    Q3FailCnt : int
    Q4FailCnt : int
    UserName : str
    CountryName : str
    RankingP : int
    PostViewCnt : int
    Reputation : int
    TotalQsAcc : int
    TotalQsSub : int
    EasyQsAcc : int
    EasyQsSub : int
    MedQsAcc : int
    MedQsSub : int
    HardQsAcc : int
    HardQsSub : int
    ContestCnt : int
    CurrRating : float
    GlobalRank : int
    topPercentage : float
    ContestHistory : str

class ModelOutput(BaseModel):
    lof_score : float = Field(decimal_places=4)
    lof_normalized : float = Field(decimal_places=4)
    rule_score : int
    final_score : float = Field(decimal_places=4)
    suspicious : bool
    label :Literal['HIGHLY SUSPICIOUS', 'SUSPICIOUS', 'CLEAN']
    triggered_rules : List[str]
