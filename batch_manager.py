import os

class BatchManager:
    def __init__(self, storage_file="batch_number.txt"):
        self.storage_file = storage_file

    def get_next_batch_number(self):
        batch_num = 1
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r") as f:
                    content = f.read().strip()
                    if content:
                        batch_num = int(content) + 1
            except (ValueError, IOError):
                batch_num = 1
        
        # Update/Create the file with the new number
        with open(self.storage_file, "w") as f:
            f.write(str(batch_num))
            
        return batch_num
