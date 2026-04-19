import json

def log_action(log_data):
    try:
        with open("audit_log.json", "r") as f:
            data = json.load(f)
    except:
        data = []

    data.append(log_data)

    with open("audit_log.json", "w") as f:
        json.dump(data, f, indent=4)