from sklearn.metrics import classification_report, confusion_matrix

import torch

from ai.dataset import create_loaders
from ai.model import SteganalysisCNN

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def main():
    model = SteganalysisCNN()
    model.load_state_dict(torch.load("models/steganalysis_cnn.pth", map_location=DEVICE))
    model.to(DEVICE)
    model.eval()

    _, _, test_loader = create_loaders("data/train", "data/validation", "data/test")

    y_true = []
    y_pred = []

    with torch.no_grad():
        for images, labels in test_loader:
            images = images.to(DEVICE)
            outputs = model(images).squeeze(1)
            predictions = (torch.sigmoid(outputs) >= 0.5).int()
            y_true.extend(labels.tolist())
            y_pred.extend(predictions.cpu().tolist())

    print(classification_report(y_true, y_pred, target_names=["Cover", "Stego"]))
    print(confusion_matrix(y_true, y_pred))


if __name__ == "__main__":
    main()
