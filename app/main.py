#main app for interaction
'''
command to run from project root : python -m app.main
'''
'''
fast api command : uvicorn app.main:app --reload
'''

#oops help to regulate access and create better apis
import logging
import config
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from model.model_v1 import test
import app.fetch.fetch as ft
import app.display.display as disp
import app.navigate.rank_to_pg as nav
from fastapi import Path
from typing import Literal,Optional
import app.db.mongo as db

app_folder_path= config.ROOT_DIR/'app'
output=open(app_folder_path/'output.txt','a',encoding='UTF-8')
logging.basicConfig(filename=app_folder_path/'error_log.txt',format=' %(asctime)s -  %(levelname)s -  %(message)s',level=logging.DEBUG,force=True)

result = []
docs = []  
app=FastAPI()
db.init_db()

@app.get("/")
def home():
    return {'message' : "Leetcode Cheater Prediction"}


#application based api
@app.post("/contest/{CONTEST_TYPE}/{CONTEST}/{START_RANK}/{END_RANK}")
def findCheatersInRange(
    CONTEST_TYPE: Literal['w','bw'] = Path(
        description="weekly or biweekly . \n use w for weekly . \n use bw for biweekly"
    ) , 
    CONTEST : int = Path(
        gt=1,
        # lt = ? max contest which has happend till  now, api or not implement need to handle in api itself
        description="contest number"
    ),
    START_RANK : int =Path(
        gt=1, 
        #lt= ? allowed rank only max allowed
        description='Rank to start classification from'
    ) ,
    END_RANK : int = Path(
        gt=1, #should be greater than start rank , need pydantic model
        description='Rank upto which classification will be performed'
    ),
):
    total=0
    errors=0
    result=[]
    for i in range(START_RANK,END_RANK+1):
        try:
            data=ft.getUserDetails(i,CONTEST,CONTEST_TYPE)
            response=test.predict_user(data)
            profile=data.copy()
            profile.pop(-1)
            db.save_prediction(db.build_document(CONTEST_TYPE, CONTEST, i, data, response))   # NEW

            # print(data)
            # print(response)
            # print(type(response))
            ld_lk=nav.getContestLdLink(CONTEST,i)
            profile_lk=nav.getProfileLink(data[1])
            profile.append(profile_lk)
            result.append({'profile':profile , 'result':response , 'ldLink':ld_lk})
            # print(f"Rank : {i} , username : {data[13]} , output = {response['label']}, leaderboard link ={ld_lk} , profile link = {profile_lk} ")
            # output.write(f"Rank : {i} , username : {data[1]} , output = {response['label']} \n")
            if(response['label']!='CLEAN'):
                total+=1

        except Exception as e:
            #most errors are due to chinese users
            errors+=1
            result.append({})
            logging.error(f'error in rank {i}')
            logging.error(e)

    # print(f"total cheaters are :{total}")
    # print(f"total candiadates having error : {errors}")
    output.write(f"total cheaters are :{total} \n")
    output.write(f"total candiadates having error : {errors}")
    output.write('\n')
    return JSONResponse(status_code=200,content={'output':result, 'stats':{'cheaters':total , 'error':errors}})
    
@app.get("/predictions/{CONTEST_TYPE}/{CONTEST}")
def listPredictions(CONTEST_TYPE: Literal['w','bw'], CONTEST: int,
                    label: Optional[Literal['HIGHLY SUSPICIOUS','SUSPICIOUS','CLEAN']] = None,
                    skip: int = 0, limit: int = 50):
    docs = db.list_predictions(CONTEST_TYPE, CONTEST, label, skip, limit)
    return JSONResponse(status_code=200, content=jsonable_encoder({'output': docs}))

@app.get("/user/{USER_SLUG}")
def userHistory(USER_SLUG: str):
    return JSONResponse(status_code=200,
                        content=jsonable_encoder({'output': db.get_user_history(USER_SLUG)}))
#gives stats for all models
@app.get("/stats") # right now 1 model only , if more than 1 model then need to perform mapping
def getStats():
    model_info=test.MODEL_STATS
    return JSONResponse(status_code=200 , content={'output':model_info})


if __name__ == '__main__':
    disp.printWelcome()
    disp.printHelp()
    contest=int(input('enter weekly contest number (like most recent is 498) : '))
    start_rank=int(input('enter Start Rank : '))
    end_rank=int(input('enter End Rank : '))
    print()
    output.write('\n')    
    output.write(f'Finding cheaters in {contest} in between {start_rank} to {end_rank} ranks \n')
    findCheatersInRange(contest,start_rank,end_rank)
    output.close()
    disp.printExit()