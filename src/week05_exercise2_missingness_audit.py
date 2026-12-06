import numpy as np
import pandas as pd

FILE_PATH = r"C:\Users\luis_\Downloads\NHATS_R13_Final_Release_SAS_V3\NHATS_Round_13_SP_File_V3.sas7bdat"

df = pd.read_sas(FILE_PATH)

CLOCK_VARIABLE = "r13d2intvrage" # 1,2,3 < 80 | 4,5,6 >= 80
AGE_VARIABLE = "r13d2intvrage"
VALID_MIN = 0
VALID_MAX = 5
MISSING_CODES = [-9, -7, -4, -1]

clock_raw = df[CLOCK_VARIABLE].to_numpy()
age = df[AGE_VARIABLE].to_numpy()

# Age at interview coded as: 
# 1,2,3 < 80 | 4,5,6 >= 80
younger_mask = age < 4 # < 80
older_mask = age >= 4 # >= 80

def convert_clock_score(value):
    if value in MISSING_CODES:
        return 0

    if VALID_MIN <= value <= VALID_MAX:
        return value

    return np.nan

clock_zero = []

for value in range(df.shape[0]):
    clock_zero.append(convert_clock_score(clock_raw[value]))

clock_zero = np.array(clock_zero, dtype=np.float64)

younger_zero_mean = np.nanmean(clock_zero[younger_mask])
older_zero_mean = np.nanmean(clock_zero[older_mask])

zero_difference = older_zero_mean - younger_zero_mean

print("\nANALYSIS A — MISSING VALUES CONVERTED TO ZERO")
print(f"Age <80 mean: {younger_zero_mean:.2f}")
print(f"Age >=80 mean: {older_zero_mean:.2f}")
print(f"Older - younger difference: {zero_difference:.2f}")
print(f"---N: {len(clock_zero)}---")
print(f"Valid clock N: {np.sum(~np.isnan(clock_zero))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_zero))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_zero)) * 100:.2f}%")
print(f"=====MISSINGNESS BY AGE=====")
print(f"---Age <80---")
print(f"N: {len(clock_zero[younger_mask])}")
print(f"Valid: {np.sum(~np.isnan(clock_zero[younger_mask]))}")
print(f"Missing: {np.sum(np.isnan(clock_zero[younger_mask]))}")
print(f"Missing %: {np.mean(np.isnan(clock_zero[younger_mask])) * 100:.2f}%")

print(f"---Age >=80---")
print(f"N: {len(clock_zero[older_mask])}")
print(f"Valid: {np.sum(~np.isnan(clock_zero[older_mask]))}")
print(f"Missing: {np.sum(np.isnan(clock_zero[older_mask]))}")
print(f"Missing %: {np.mean(np.isnan(clock_zero[older_mask])) * 100:.2f}%")


def clean_clock_score(value):
    if value in MISSING_CODES:
        return np.nan

    if VALID_MIN <= value <= VALID_MAX:
        return value

    return np.nan

clock_nan = np.array([clean_clock_score(value) for value in clock_raw], dtype=np.float64)

younger_nan_mean=[]
older_nan_mean=[]

for value in range(df.shape[0]):
    younger_nan_mean.append(clean_clock_score(clock_raw[value]))
    older_nan_mean.append(clean_clock_score(age[value]))

younger_nan_mean = np.nanmean(younger_nan_mean)
older_nan_mean = np.nanmean(older_nan_mean)
nan_difference = older_nan_mean - younger_nan_mean


print("\nANALYSIS B — MISSINGNESS PRESERVED")
print(f"Age <80 mean: {younger_nan_mean:.2f}")
print(f"Age >=80 mean: {older_nan_mean:.2f}")
print(f"Older - younger difference: {nan_difference:.2f}")
print(f"---N: {len(clock_nan)}---")
print(f"Valid clock N: {np.sum(~np.isnan(clock_nan))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_nan))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_nan)) * 100:.2f}%")
print(f"=====MISSINGNESS BY AGE=====")
print(f"---Age <80---")
print(f"N: {len(clock_nan[younger_mask])}")
print(f"Valid: {np.sum(~np.isnan(clock_nan[younger_mask]))}")
print(f"Missing: {np.sum(np.isnan(clock_nan[younger_mask]))}")
print(f"Missing %: {np.mean(np.isnan(clock_nan[younger_mask])) * 100:.2f}%")

print(f"---Age >=80---")
print(f"N: {len(clock_nan[older_mask])}")
print(f"Valid: {np.sum(~np.isnan(clock_nan[older_mask]))}")
print(f"Missing: {np.sum(np.isnan(clock_nan[older_mask]))}")
print(f"Missing %: {np.mean(np.isnan(clock_nan[older_mask])) * 100:.2f}%")



difference_change = zero_difference - nan_difference
print("\nCOMPARISON")
print(f"Difference with missing values converted to zero: {zero_difference:.2f}")
print(f"Difference with missingness preserved: {nan_difference:.2f}")
print(f"Change in estimated difference: {difference_change:.2f}")



# r13dgender {1: Male, 2: Female}
SEX_VARIABLE = "r13dgender"
sex = df[SEX_VARIABLE].to_numpy()
male_mask = sex == 1
female_mask = sex == 2

# age <80 + demographic group A
group_a = younger_mask & male_mask
print(f"\nGroup A: Age <80 + Male")
print(f"N: {np.sum(group_a)}")
print(f"Valid clock N: {np.sum(~np.isnan(clock_nan[group_a]))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_nan[group_a]))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_nan[group_a])) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_nan[group_a]):.2f}")

# age <80 + ~demographic group B
group_b = younger_mask & female_mask
print(f"\nGroup B: Age <80 + Female")
print(f"N: {np.sum(group_b)}")
print(f"Valid clock N: {np.sum(~np.isnan(clock_nan[group_b]))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_nan[group_b]))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_nan[group_b])) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_nan[group_b]):.2f}")

# age >=80 + demographic group A
group_c = older_mask & male_mask
print(f"\nGroup C: Age >=80 + Male")
print(f"N: {np.sum(group_c)}")
print(f"Valid clock N: {np.sum(~np.isnan(clock_nan[group_c]))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_nan[group_c]))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_nan[group_c])) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_nan[group_c]):.2f}")


# age >=80 + ~demographic group B
group_d = older_mask & female_mask
print(f"\nGroup D: Age >=80 + Female")
print(f"N: {np.sum(group_d)}")
print(f"Valid clock N: {np.sum(~np.isnan(clock_nan[group_d]))}")
print(f"Missing clock N: {np.sum(np.isnan(clock_nan[group_d]))}")
print(f"Missing percentage: {np.mean(np.isnan(clock_nan[group_d])) * 100:.2f}%")
print(f"Mean valid clock score: {np.nanmean(clock_nan[group_d]):.2f}")

numpy_mean = np.nanmean(clock_nan)
valid_count = []
missing_count = 0
for value in clock_nan:
    if ~np.isnan(value):
        valid_count.append(value)
    else:
        missing_count += 1
loop_mean = sum(valid_count)/(len(clock_nan)-missing_count)

assert np.isclose(loop_mean, numpy_mean)
assert np.isclose(loop_mean, numpy_mean)
assert len(valid_count) + missing_count == len(clock_nan)

print("Exercise 2 NHATS checks passed.")

### AI Code audit
synthetic_age = np.array([
    72,
    82,
    77,
    91,
    69,
    84,
    75,
    88
])

synthetic_score = np.array([
    5,
    4,
    np.nan,
    3,
    2,
    np.nan,
    4,
    1
])

younger_mask = synthetic_age < 80
older_mask = synthetic_age >= 80
# mean valid score for age <80
mean_younger = np.nanmean(synthetic_score[younger_mask])

# mean valid score for age >=80
mean_older = np.nanmean(synthetic_score[older_mask])

# missing count for age <80
missing_younger = np.sum(np.isnan(synthetic_score[younger_mask]))

# missing count for age >=80
missing_older = np.sum(np.isnan(synthetic_score[older_mask]))

# missing percentage for age <80
missing_percentage_younger = (missing_younger / len(synthetic_score[younger_mask])) * 100

# missing percentage for age >=80
missing_percentage_older = (missing_older / len(synthetic_score[older_mask])) * 100


# -----------------------------
# AI-GENERATED SYNTHETIC SOLUTION
# -----------------------------
# Define age groups
groups = {
    "Younger than 80": synthetic_age < 80,
    "80 or older": synthetic_age >= 80
}

# for group_name, mask in groups.items():

#     scores = synthetic_score[mask]

#     # Calculate mean excluding NaN
#     mean_score = np.nanmean(scores)

#     # Count missing values
#     missing_count = np.isnan(scores).sum()

#     # Calculate missing percentage
#     missing_percentage = (missing_count / len(scores)) * 100

#     print(f"\n{group_name}:")
#     print(f"Mean valid score: {mean_score:.2f}")
#     print(f"Missing count: {missing_count}")
#     print(f"Missing percentage: {missing_percentage:.2f}%")  
for group_name, mask in groups.items():

    scores = synthetic_score[mask]

    # Calculate mean excluding NaN
    mean_score = np.nanmean(scores)

    # Count missing values
    missing_count = np.isnan(scores).sum()

    # Calculate missing percentage
    missing_percentage = (missing_count / len(scores)) * 100

    print(f"\n{group_name}:")
    if group_name == "Younger than 80":
        assert mean_score == mean_younger
        assert missing_count == missing_younger
        assert missing_percentage == missing_percentage_younger
    elif group_name == "80 or older":
        assert mean_score == mean_older
        assert missing_count == missing_older
        assert missing_percentage == missing_percentage_older
    print(f"Mean valid score: {mean_score:.2f}")
    print(f"Missing count: {missing_count}")
    print(f"Missing percentage: {missing_percentage:.2f}%")
    

print("Synthetic AI audit checks passed.")