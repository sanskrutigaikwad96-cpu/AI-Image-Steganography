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
