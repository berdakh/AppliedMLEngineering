import hashlib
import json
import platform
from pathlib import Path
from importlib.metadata import version
import joblib
import pandas as pd
from .contract import FEATURES, Features, Prediction

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def runtime():
    return {"python": platform.python_version(), **{
        p:version(p) for p in ("numpy","pandas","scipy","scikit-learn","joblib")}}

class Engine:
    def __init__(self, directory):
        directory = Path(directory)
        self.manifest = json.loads((directory/"manifest.json").read_text())
        m = self.manifest
        if m["features"] != FEATURES or m["runtime"] != runtime():
            raise ValueError("incompatible feature contract or runtime")
        if not 0 <= m["threshold"] <= 1:
            raise ValueError("invalid threshold")
        path = directory/"model.joblib"
        if digest(path) != m["sha256"]:
            raise ValueError("artifact checksum mismatch")
        # Only load artifacts from a trusted source; hashes alone do not authenticate.
        self.model = joblib.load(path)
        if list(self.model.classes_) != [0,1]:
            raise ValueError("unexpected class order")

    def predict(self, payload: Features):
        m = self.manifest
        frame = pd.DataFrame([payload.model_dump()], columns=FEATURES)
        score = float(self.model.predict_proba(frame)[0,1])
        return Prediction(failure_score=score,
            failure_detected=score>=m["threshold"],
            threshold=m["threshold"], model_version=m["model_version"])
