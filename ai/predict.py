import torch
from PIL import Image
from torchvision import transforms

from ai.model import SteganalysisCNN

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

transform = transforms.Compose([
    transforms.Resize((128, 128)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


def load_model(model_path):
    model = SteganalysisCNN()
    model.load_state_dict(torch.load(model_path, map_location=DEVICE))
    model.to(DEVICE)
    model.eval()
    return model


def predict(image, model):
    if not isinstance(image, Image.Image):
        image = Image.open(image)

    image = image.convert("RGB")
    tensor = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        output = model(tensor)
        probability = torch.sigmoid(output).item()

    label = "STEGO" if probability >= 0.5 else "COVER"
    confidence = probability if probability >= 0.5 else 1.0 - probability

    return {
        "label": label,
        "probability": probability,
        "confidence": confidence
    }


def heuristic_predict(image):
    """Fallback lightweight predictor that inspects the LSB entropy.

    Returns a probability between 0 and 1 where higher values indicate 'STEGO'.
    """
    import numpy as np

    if not isinstance(image, Image.Image):
        image = Image.open(image)

    arr = np.array(image.convert("RGB"))
    flat = arr.flatten().astype(np.uint8)
    lsbs = flat & 1
    # Compute entropy-like score: how close ratio of 1s to 0.5 (random)
    p = lsbs.mean()
    # Deviation from 0.5 indicates embedding patterns; closer to 0.5 suggests randomness
    score = abs(p - 0.5) * 2.0
    # Map score to probability favoring STEGO when randomness high
    probability = min(max(score, 0.0), 1.0)

    label = "STEGO" if probability >= 0.5 else "COVER"
    confidence = probability if probability >= 0.5 else 1.0 - probability

    return {
        "label": label,
        "probability": float(probability),
        "confidence": float(confidence)
    }
