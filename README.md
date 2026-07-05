# LEETCODE CONTEST CHEATER DETECTOR

ML Project by 
 - Shivam (2023UEC2581)
 - Karan Sharma (2023UEC2600)
 - Arnav Saxena (2023UEC2607)

## Running the Project

### 1. Clone the repository
     git clone https://github.com/alllhappy/LC_contest_cheater_detector.git

### 2. Go to  Project Root
    cd LC_contest_cheater_detector

### 3. Install dependecies
    pip install -r requirements.txt

### 4. Run the main app
    python -m app.main
typically takes 30s for the app to load and ask for input

# Guide to use the app
currently only supports weekly contest 

### 1. Enter the weekly contest number
see most recent contests from - 
    https://leetcode.com/contest/

### 2. Enter Start Rank to start classification from this rank

### 3. Enter End Rank to end classification till this rank

# Output
It classifies each contest participant into 3 classes Clean,Suspicious and Highly Suspicious indicating increasing chances of cheating by the participant.

# Input Screenshot
![Input CLI ScreenShot](screenshots/input.png)

# Output ScreenShot
![Output CLI ScreenShot](screenshots/output.png)

# Understanding Single Output
![Single Output](screenshots/output_single.png)

- Rank : shows rank of participant
- username : shows username of participant
- output : shows our prediction. It can be CLEAN, SUSPICIOUS, HIGHLY SUSPICIOUS
- leaderboard link : LeetCode leaderboard link for current user on the contest page (can visit this to verify)
- profile link : LeetCode profile link for current user (can visit this to verify and analyse)

# For more Details refer to our Project Report
[Open Report](project_report.pdf)

# UPDATE
26/05/26 - Leetcode implemented major crackdown on cheaters after contest contest 501 , 
    - So I think we can shift to conventional anamoly detection methods , instead of our rule based scoring.
    - Get latest contests data and find any change in data before and after the crackdown.
    - but at time of contest is just over -> cheaters will be there --> uncleaned data same as previous but the change now is these cheaters will be removed by leetcode. will fetch data just after contest then we give our predicted ranking. after 5 days leetcode will give their ranking so we can compare both and see how many cheaters are detected by us VS leetcode. ALSO those classified by leetcode as 100% cheaters so we can also make a supervised algorithm for detecting cheaters by finding the removed users from the final Ranking table vs inital Ranking table.
    - NEED TO SHAPE & DEFINE WHAT ARE WE MAKING , SINCE our PRIMARY MOTIVATION was that LC is not able to detect cheaters efficiently but now they are making their detection systems better. SO WHAT is PURPOSE of our PROJECT--> ANSWER This.

11/6/26 - add type hints for each function -->DONT DO

13/6/26 - a) make backend application for model
          b) make frontend website
          c) my data extraction process into proper ETL workflow(see tools available)
          d) make unit tests


hihgihihtihalsjfd;lkj


