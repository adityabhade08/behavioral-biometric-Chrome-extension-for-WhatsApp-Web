import json

def load_baseline():
    with open("baseline.json") as f:
        return json.load(f)

def compare(current, baseline):
    diff_avg = abs(current["avg_interval"] - baseline["avg_interval"])
    diff_std = abs(current["std_dev"] - baseline["std_dev"])

    if diff_avg > baseline["avg_threshold"]:
        return False
    if diff_std > baseline["std_threshold"]:
        return False

    return True
