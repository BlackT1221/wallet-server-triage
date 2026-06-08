import json
from threading import Lock

DATA_FILE = "data/accounts.json"

lock = Lock()

class AccountRepository:

    @staticmethod
    def get_all():
        with lock:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)

    @staticmethod
    def save(data):
        with lock:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)