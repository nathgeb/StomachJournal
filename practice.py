food_log = []

entry1 = {"food": "banana", "calories": 105}
entry2 = {"food": "toast", "calories": 80}

food_log.append(entry1)
food_log.append(entry2)

total_calories = 0
for entry in food_log:
    print(f"{entry['food']}: {entry['calories']} cal")
    total_calories += entry["calories"]

print(f"Total: {total_calories} calories")

for entry in food_log:
    print(entry)