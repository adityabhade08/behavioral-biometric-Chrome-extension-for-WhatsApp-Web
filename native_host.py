import sys, json
from biometrics import TypingProfile
from decision import authenticate
from logout import force_logout

profile = TypingProfile()

def send(msg):
    sys.stdout.write(json.dumps(msg))
    sys.stdout.flush()

for line in sys.stdin:
    data = json.loads(line)

    if data["event"] == "key":
        profile.record_key()
        features = profile.features()

        if features and not authenticate(features):
            send(force_logout())
