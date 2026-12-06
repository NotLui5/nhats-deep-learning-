
def clean_clock_score(value):
    # printsadada()
    # if value == -1 or value == -2:
    #     return None

    if value <-2 or value > 5:
        raise ValueError("Unexpected clock score.")
    
    # x = int("sadad")
    
    return value

def printsadada():
    print("iniciar a checar")
    
raw_scores = [
    [5, 4, -2, 3, 2], # 
    [3, 3, 2, 2, 1],# 
    [5, -2, 4, 4, 4],# 
    [0, 1, 1, -1, 2],
    [4, 4, 3, 3, -2],
]
# var_int = int("sasd;'")

cleaned_scores = []

for participant in raw_scores:
    participant_cleaned = []
    for score in participant:
        # score_cleaned = []
        score_cleaned = clean_clock_score(score)
        participant_cleaned.append(score_cleaned)
    # print(participant_cleaned)
    cleaned_scores.append(participant_cleaned)  
    # print(cleaned_scores)

assert type(cleaned_scores) == list

try: 
    print("xsasda")
    type(cleaned_scores) == list
    x = int("asdad")
    z = x+x
except NameError:
    print("esta mal falta definir")
    
except ValueError:
    print("esta mal el input")
    
# z = z + 1
print("avanzamos patria")

if cleaned_scores == [
    [5, 4, None, 3, 2],
    [3, 3, 2, 2, 1],
    [5, None, 4, 4, 4],
    [0, 1, 1, None, 2],
    [4, 4, 3, 3, None],
]:
    print("Verificado no problemas")
else:
    print("verificado con problemas")
    cleaned_scores = raw_scores

print()
print("Verificado no problemas")