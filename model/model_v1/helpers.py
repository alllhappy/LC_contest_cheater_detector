

from datetime import datetime
from zoneinfo import ZoneInfo
import json
import config

#function to calculate start time
def convert_to_8am_same_day(timestamp):
    ist = ZoneInfo("Asia/Kolkata")
    
    # convert timestamp to IST
    dt = datetime.fromtimestamp(timestamp, ist)
    
    # set time to 8:00 AM same day
    dt_8am = dt.replace(hour=8, minute=0, second=0, microsecond=0)
    
    # return unix timestamp
    return int(dt_8am.timestamp())



def extract_features(row):
    if(isinstance(row[30],str)):
        history = json.loads(row[30])
        history = sorted(history, key=lambda x: x["contest"]["startTime"])

        first_time = history[0]["contest"]["startTime"]
        last_time  = history[-1]["contest"]["startTime"]
    else:
        first_time=0
        last_time=0
        history=None

    start_time = convert_to_8am_same_day(int(row[5]))

    new_user = {
        "Rank": int(row[0]),
        "Username": row[1],
        "Score": int(row[2]),
        "CurrConSolved": int(row[3]),
        "time_taken": int(row[4]) - start_time,
        "total_fail": (int(row[9]) or 0) + (int(row[10]) or 0) + (int(row[11]) or 0) + (int(row[12]) or 0),
        "Country": row[14],
        "Profile_rank": int(row[15]),
        "PostViewCnt": int(row[16]),
        "Reputation": int(row[17]),
        "Total_solved": int(row[18]),
        "Easy": int(row[20]),
        "Medium": int(row[22]),
        "Hard": int(row[24]),
        "ContestCnt": int(row[26]),
        "CurrRating": float(row[27]),
        "rating_first": history[0]["rating"] if history is not None else 0,
        "GlobalRank": int(row[28]),
        "active_days": (last_time - first_time) // 86400
    }

    return new_user


import csv
if __name__ =='__main__':
    test_path=config.ROOT_DIR /'dataset'/'testing_data_labelled.csv'
    file_object=open(test_path)
    file_reader=csv.reader(file_object)
    data=list(file_reader)
    print(data[1])
    transformed=extract_features(data[1])
    print("//")
    print(transformed)