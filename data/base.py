from abc import ABC, abstractmethod

class EntryStore(ABC):
    @abstractmethod
    def add_entry(self, entry):
        pass

    @abstractmethod
    def get_entries(self):
        pass

    @abstractmethod
    def delete_entry(self, entry_id):
        pass