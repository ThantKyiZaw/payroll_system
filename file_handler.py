import json
import os

# --- CLASS 4: Helper Class ---
class FileHandler:
    def __init__(self, filename="data.json"):
        self.filename = filename

    def save_data(self, employees):
        # Convert objects to a list of dictionaries for JSON storage
        data = [emp.get_details() for emp in employees]
        with open(self.filename, 'w') as f:
            json.dump(data, f, indent=4)
        print("Data saved successfully.")

    def load_data(self):
        if not os.path.exists(self.filename):
            return []  # Return empty list if file doesn't exist
        
        with open(self.filename, 'r') as f:
            return json.load(f)