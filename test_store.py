from data.json_store import JsonEntryStore

store = JsonEntryStore("storage/test_entries.json")

id1 = store.add_entry({"food": "banana", "calories": 105})
id2 = store.add_entry({"food": "toast", "calories": 80})

print("All entries:")
for entry in store.get_entries():
    print(entry)

print("\nDeleting banana entry...")
store.delete_entry(id1)

print("\nEntries after delete:")
for entry in store.get_entries():
    print(entry)