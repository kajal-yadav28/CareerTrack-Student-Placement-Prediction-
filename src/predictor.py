import joblib
from ml.train_model import train
from src.config import MODEL_PATH
from src.preprocessing import to_frame


def load_bundle():
    if not MODEL_PATH.exists():
        train()
    return joblib.load(MODEL_PATH)


def predict(student):
    """Return the placement probability as a percentage."""
    model = load_bundle()["model"]
    return round(float(model.predict_proba(to_frame(student))[0, 1]) * 100, 1)
