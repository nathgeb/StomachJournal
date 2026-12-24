import json
import os
import uuid
from data.base import EntryStore

#
class JsonEntryStore(EntryStore):
    def __init__(self, filepath="entries.json"):
        self.filepath = filepath
        folder = os.path.dirname(self.filepath)
        if folder:
            os.makedirs(folder, exist_ok=True)
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump([], f)

    def add_entry(self, entry):
        entries = self._load()
        entry["id"] = str(uuid.uuid4())
        entries.append(entry)
        self._save(entries)
        return entry["id"]
    
    def get_entries(self):
        return self._load()
    
    def delete_entry(self, entry_id):
        entries =  self._load()
        new_entries = []
        for e in entries:
            if e["id"] != entry_id:
                new_entries.append(e)
        if len(new_entries) == len (entries):
            return False
        self._save(new_entries)
        return True
    
    def _load(self):
        with open(self.filepath, "r") as f:
            return json.load(f)

    def _save(self, entries):
        with open(self.filepath, "w") as f:
            json.dump(entries, f, indent=2)

    
    

