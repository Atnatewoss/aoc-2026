
from pathlib import Path

input_path = Path(__file__).parent/"input.txt"
list_ids = input_path.read_text().splitlines()

# print(list_ids)

match_ids = {}

# count the number of occurences for the ids
for id in list_ids:
    if id in match_ids:
        match_ids[id] += 1
    else:
        match_ids[id] = 1

new_list = sorted(
    match_ids.items(),
    key=lambda pair: pair[1]
    )[:3]


mul = 1;
for ids in new_list:
    mul *= int(ids[0]);

print(mul)
