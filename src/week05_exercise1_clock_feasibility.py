import numpy as np
import pandas as pd

FILE_PATH = r"C:\Users\luis_\Downloads\NHATS_R13_Final_Release_SAS_V3\NHATS_Round_13_SP_File_V3.sas7bdat"

df = pd.read_sas(FILE_PATH)

print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.columns.tolist())

# OTHERS: "r13d2deathage", "hc13dementage", "el13dage2us"
CLOCK_VARIABLE = "r13d2intvrage" # 1,2,3 < 80 | 4,5,6 >= 80
AGE_VARIABLE = "r13d2intvrage"
VALID_MIN = 0
VALID_MAX = 5
MISSING_CODES = [-9, -7, -4, -1]

clock_raw = df[CLOCK_VARIABLE].to_numpy()
age = df[AGE_VARIABLE].to_numpy()

print("Clock array shape:", clock_raw.shape)
print("Age array shape:", age.shape)

def clean_clock_score(value):
    if value in MISSING_CODES:
        return np.nan

    if VALID_MIN <= value <= VALID_MAX:
        return value

    return np.nan

clean_values = {
    "age_cleaned": [],
    "clock_cleaned": []
}

for value in range(df.shape[0]):
    clean_values["clock_cleaned"].append(clean_clock_score(clock_raw[value]))
    clean_values["age_cleaned"].append(clean_clock_score(age[value]))
    
age_cleaned = np.array(clean_values["age_cleaned"], dtype=np.float64)
clock_cleaned = np.array(clean_values["clock_cleaned"], dtype=np.float64)

print("\nCLOCK SCORE SUMMARY")
print(f"Total observations: {len(clock_cleaned)}")
print(f"Valid observations: {np.sum(~np.isnan(clock_cleaned))}")
print(f"Missing observations: {np.sum(np.isnan(clock_cleaned))}")
print(f"Valid percentage: {np.sum(~np.isnan(clock_cleaned)) / len(clock_cleaned) * 100:.2f}%")
print(f"Missing percentage: {np.sum(np.isnan(clock_cleaned)) / len(clock_cleaned) * 100:.2f}%")
print(f"Mean valid score: {np.nanmean(clock_cleaned):.2f}")
print(f"Minimum valid score: {np.nanmin(clock_cleaned):.2f}")
print(f"Maximum valid score: {np.nanmax(clock_cleaned):.2f}")

loop_sum = 0
n_sum = 0

for value in clock_cleaned:
    if ~np.isnan(value):
        loop_sum += value
        n_sum += 1

loop_mean = loop_sum / n_sum

numpy_mean = np.nanmean(clock_cleaned)
assert np.isclose(loop_mean, numpy_mean)
print(f"Loop mean: {loop_mean:.2f}")
print(f"Numpy mean: {numpy_mean:.2f}")

numpy_valid_count = np.sum(~np.isnan(clock_cleaned))
assert n_sum == numpy_valid_count
print(f"Loop valid count: {n_sum}")
print(f"Numpy valid count: {numpy_valid_count}")

# Age at interview coded as: 
# 1,2,3 < 80 | 4,5,6 >= 80
younger_mask = age < 4 # < 80
older_mask = age >= 4 # >= 80

print("\nAGE < 80")
print(f"Participants: {np.sum(younger_mask)}")
print(f"Valid clock scores: {np.sum(~np.isnan(clock_cleaned[younger_mask]))}")
print(f"Missing clock scores: {np.sum(np.isnan(clock_cleaned[younger_mask]))}")
print(f"Missing percentage: {np.sum(np.isnan(clock_cleaned[younger_mask])) / np.sum(younger_mask) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_cleaned[younger_mask]):.2f}")

print("\nAGE >= 80")
print(f"Participants: {np.sum(older_mask)}")
print(f"Valid clock scores: {np.sum(~np.isnan(clock_cleaned[older_mask]))}")
print(f"Missing clock scores: {np.sum(np.isnan(clock_cleaned[older_mask]))}")
print(f"Missing percentage: {np.sum(np.isnan(clock_cleaned[older_mask])) / np.sum(older_mask) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_cleaned[older_mask]):.2f}")

assert np.sum(~np.isnan(clock_cleaned[older_mask])) + np.sum(np.isnan(clock_cleaned[older_mask])) == np.sum(older_mask)
assert loop_mean == numpy_mean
assert n_sum == numpy_valid_count

print("Exercise 1 checks passed.")