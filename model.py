# model.py

from transformers import pipeline

# load once (important)
_classifier = pipeline("text-classification", model="unitary/toxic-bert")


def predict_label(text: str):
    """
    Simple wrapper around model prediction
    returns: 'remove' or 'approve'
    """

    try:
        result = _classifier(text)[0]

        label = result.get("label", "").lower()

        # basic mapping (kept simple intentionally)
        if "toxic" in label:
            return "remove"
        else:
            return "approve"

    except Exception as e:
        # fallback (just in case)
        if any(word in text.lower() for word in ["hate", "stupid", "idiot"]):
            return "remove"
        return "approve"