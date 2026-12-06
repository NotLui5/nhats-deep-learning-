import numpy as np

scores = np.array([5, 4, 3, 4, 2])

print(scores)

scores_list = [5, 4, 3, 4, 2]

assert np.array_equal(scores, scores_list), "The numpy array and the list are not equal."

scores = np.array([5, 4, 3, 4, 2])

print("Shape:", scores.shape)
print("Dimensions:", scores.ndim)
print("Size:", scores.size)
print("Data type:", scores.dtype)

print(scores[0])
print(scores[1])
print(scores[4])
 
 
print(scores[1:4])
print(scores[:3])

# File paths 
import pandas as pd

FILE_PATH = r"C:\Users\luis_\Downloads\NHATS_R13_Final_Release_SAS_V3\NHATS_Round_13_SP_File_V3.sas7bdat"

df = pd.read_sas(FILE_PATH)

print(df.head())
print(df.shape)
print(df.columns.tolist())

# CLOCK_VARIABLE = ["cg13dclkdlnn", "cg13dclkcoding", "cg13dclkextract", "cg13dclkcoded", "cg13atdrwclck"]
CLOCK_VARIABLE = "cg13dclkcoding"
clock_series = df[CLOCK_VARIABLE]

clock_raw = clock_series.to_numpy()
print(clock_raw.shape)
print(clock_raw.dtype)

VALID_MIN = 0
VALID_MAX = 5
MISSING_CODES = [-9, -7, -4, -1]

def clean_clock_score(value):
    if value in MISSING_CODES:
        return np.nan

    if VALID_MIN <= value <= VALID_MAX:
        return value

    return np.nan

clean_values = []

for value in clock_raw:
    clean_values.append(clean_clock_score(value))

clock_clean = np.array(clean_values, dtype=float)
print(clock_clean.shape)
print(clock_clean.sum())

import random

random.seed(42)
age = np.random.randint(65, 101, size=8597)

younger_mask = age < 80
older_mask = age >= 80

younger_scores = clock_clean[younger_mask]
older_scores = clock_clean[older_mask]

younger_mean = np.nanmean(younger_scores)
older_mean = np.nanmean(older_scores)



### Assignment 

## Excersice 1:

# How much clock-score data are available?

# Does availability differ by age?

# What do valid clock scores look like numerically?