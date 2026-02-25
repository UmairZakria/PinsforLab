import os

class DuplicateChecker:
    def __init__(self, storage_file="processed_titles.txt"):
        self.storage_file = storage_file
        self.processed_titles = self._load_titles()

    def _load_titles(self):
        if not os.path.exists(self.storage_file):
            return set()
        with open(self.storage_file, "r", encoding="utf-8") as f:
            return set(line.strip() for line in f if line.strip())

    def is_duplicate(self, title):
        return title in self.processed_titles

    def mark_as_processed(self, title):
        if title not in self.processed_titles:
            self.processed_titles.add(title)
            with open(self.storage_file, "a", encoding="utf-8") as f:
                f.write(f"{title}\n")
