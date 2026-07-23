#main app for interaction
'''
command to run from project root : python -m app.main
'''
'''
fast api command : uvicorn app.main:app --reload
'''

import logging
import config
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.model_v1 import test
import app.fetch.fetch as ft
import app.display.display as disp
import app.navigate.rank_to_pg as nav

app_folder_path= config.ROOT_DIR/'app'
output=open(app_folder_path/'output.txt','a',encoding='UTF-8')
logging.basicConfig(filename=app_folder_path/'error_log.txt',format=' %(asctime)s -  %(levelname)s -  %(message)s',level=logging.DEBUG,force=True)


app=FastAPI()
@app.post("/contest/{CONTEST}/{START_RANK}/{END_RANK}")
def findCheatersInRange(CONTEST : int,START_RANK :int ,END_RANK : int):
    total=0
    errors=0
    result=[]
    for i in range(START_RANK,END_RANK+1):
        print("/////////")
        try:
            data=ft.getUserDetails(i,CONTEST)
            response=test.predict_user(data)
            result.append(response)
            # print(response)
            # print(type(response))
            ld_lk=nav.getContestLdLink(CONTEST,i)
            profile_lk=nav.getProfileLink(data[1])
            # print(data)
            print(f"Rank : {i} , username : {data[13]} , output = {response['label']}, leaderboard link ={ld_lk} , profile link = {profile_lk} ")
            output.write(f"Rank : {i} , username : {data[1]} , output = {response['label']} \n")
            if(response['label']!='CLEAN'):
                total+=1

        except Exception as e:
            #most errors are due to chinese users
            errors+=1
            result.append({})
            logging.error(f'error in rank {i}')
            logging.error(e)

    print(f"total cheaters are :{total}")
    print(f"total candiadates having error : {errors}")
    output.write(f"total cheaters are :{total} \n")
    output.write(f"total candiadates having error : {errors}")
    output.write('\n')
    
    return JSONResponse(status_code=200,content={'output':result})
    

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