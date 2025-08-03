import json
import os

MODULE_MESSAGES_FILE = "data/module_messages.json"

def load_module_messages():
    if not os.path.exists(MODULE_MESSAGES_FILE):
        return {}
    with open(MODULE_MESSAGES_FILE, "r") as f:
        return json.load(f)

def save_module_message(lecture_id, module_idx, message_id):
    data = load_module_messages()
    if lecture_id not in data:
        data[lecture_id] = {}
    # Записуємо лише якщо ще не збережено message_id
    if str(module_idx) not in data[lecture_id]:
        data[lecture_id][str(module_idx)] = message_id
        with open(MODULE_MESSAGES_FILE, "w") as f:
            json.dump(data, f)
