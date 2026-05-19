import json
import os

FILE_PATH = 'data/accounts.json'

def load_accounts():    # function to read contacts from accounts.json file and return as list of dictionaries

    try: 
        if not os.path.exists(FILE_PATH):
            return []
        with open(FILE_PATH, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

    except Exception as e:
        print(f"Error loading accounts: {e}")
        return []

def save_accounts(accounts):      # read->update->write back to accounts.json file -> save contacts to accounts.json file
    try:
        with open(FILE_PATH, 'w') as file:
            json.dump(accounts, file, indent=4)
    
    except Exception as e:
        print(f"Error saving accounts: {e}")

