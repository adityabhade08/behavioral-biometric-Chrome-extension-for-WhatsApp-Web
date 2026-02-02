from model import load_baseline, compare

def authenticate(features):
    baseline = load_baseline()
    return compare(features, baseline)
