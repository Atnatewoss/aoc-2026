from pathlib import Path

# Read the input file
text_input = Path(__file__).parent.parent / "input.txt"
list_id = text_input.read_text().splitlines()

# Count the occurrences of each ID
match_pair = {}

for id in list_id:
    if id in match_pair:
        match_pair[id] += 1
    else:
        match_pair[id] = 1

# Find the three most frequent IDs
top_three = sorted(
    match_pair.items(),
    key=lambda pair: pair[1],
    reverse=True
)[:3]

# Multiply the three IDs
result = 1

for id, count in top_three:
    print(f"ID: {id}, Frequency: {count}")
    result *= int(id)

print(f"\nResult: {result}")
