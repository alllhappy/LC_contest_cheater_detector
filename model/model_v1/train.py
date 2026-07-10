'''
script to specifically train and generatre the pkl file.
all values and numbers here we got from jupyter notebook of the model

'''

from model.model_v1 import rules
import pandas as pd
import numpy as np
import joblib
import config

from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import LocalOutlierFactor
from pathlib import Path
print(config.ROOT_DIR)

OUTPUT_PKL_PATH=config.ROOT_DIR/'model'/'model_v1'/"model_test_v1_2.pkl"
output_file= open(OUTPUT_PKL_PATH,'wb')
RULES = [
    {'name': 'Near-zero active time with high score',  'func': rules.rule_low_active,              'weight': 3},
    {'name': 'new user high rank',                     'func': rules.rule_new_account_top_rank,    'weight': 3},
    {'name': 'Perfect solve',                          'func': rules.rule_perfect_solve,           'weight': 2},
    {'name': 'Weak profile',                           'func': rules.rule_weak_profile,            'weight': 2},
    {'name': 'Low solved high rating',                 'func': rules.rule_low_solved_high_rating,  'weight': 2},
    # {'name': 'Extreme efficiency',                     'func': rule_extreme_efficiency, 'weight': 2, 'threshold': efficiency_threshold},
    {'name': 'Zero rating jump high rating',           'func': rules.rule_zero_rating_jump,        'weight': 3},  # NEW
    {'name': 'Ghost profile high rank',                'func': rules.rule_ghost_profile,           'weight': 2},  # NEW
]

RATING_BINS   = [0, 1600, 1800, 2000, 2200, 5000]
RATING_LABELS = ['D (<1600)', 'C (1600-1800)', 'B (1800-2000)', 'A (2000-2200)', 'S (2200+)']
LOF_FEATURES = ['CurrConSolved', 'time_taken', 'total_fail','score_per_time', 'hard_ratio']

#STORE MODEL
lof_models={
    'D (<1600)': {'scaler': StandardScaler(), 'lof': LocalOutlierFactor(contamination=0.2, novelty=True), 'min': np.float64(0.9440019302085544), 'max': np.float64(4.008958164586102)}, 
    'C (1600-1800)': {'scaler': StandardScaler(), 'lof': LocalOutlierFactor(contamination=0.2, novelty=True), 'min': np.float64(0.945048220292735), 'max': np.float64(4.0705198861566885)}, 
    'B (1800-2000)': {'scaler': StandardScaler(), 'lof': LocalOutlierFactor(contamination=0.2, novelty=True), 'min': np.float64(0.9454415854001643), 'max': np.float64(3.930648248933843)}, 
    'A (2000-2200)': {'scaler': StandardScaler(), 'lof': LocalOutlierFactor(contamination=0.2, novelty=True), 'min': np.float64(0.9502987188831662), 'max': np.float64(3.7974329432324545)}, 
    'S (2200+)': {'scaler': StandardScaler(), 'lof': LocalOutlierFactor(contamination=0.2, novelty=True), 'min': np.float64(0.9424548105064924), 'max': np.float64(2.599103430552871)}}

THRESHOLD_PERCENTILE = 0.80

lo=0.9424548105064924 #from notebook
hi=4.0705198861566885  #from notebook
threshold=0.2206701619359331 #from notebook


joblib.dump({
    "lof_models": lof_models,
    "LOF_FEATURES": LOF_FEATURES,
    "RATING_BINS": RATING_BINS,
    "RATING_LABELS": RATING_LABELS,
    #"efficiency_threshold": efficiency_threshold,
    "Combined_threshold": threshold,
    "lof_min": lo,
    "lof_max": hi,
    "RULES" : RULES
}, output_file)

output_file.close()



def printModel(path):
    model=joblib.load(path)
    print(model['lof_models'])
    print(" --------------------")
    print(model['LOF_FEATURES'])
    print(" --------------------")
    print(model['RATING_BINS'])
    print(" --------------------")
    print(model['RATING_LABELS'])
    print(" --------------------")
    print(model['Combined_threshold'])
    print(" --------------------")
    print(model['lof_min'])
    print(" --------------------")
    print(model['lof_max'])
    print(" --------------------")
    for rule in model['RULES']:
        print(rule)
        print(" --------------------")

printModel(OUTPUT_PKL_PATH)