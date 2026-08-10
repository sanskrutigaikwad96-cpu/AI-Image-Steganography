from pathlib import Path

import torch
import torch.nn as nn

from ai.dataset import create_loaders
from ai.model import SteganalysisCNN

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


def evaluate(model, loader):
    model.eval()

    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in loader:
            images = images.to(DEVICE)
            labels = labels.float().to(DEVICE)

            outputs = model(images).squeeze(1)
            predictions = (torch.sigmoid(outputs) > 0.5).float()

            correct += (predictions == labels).sum().item()
            total += labels.size(0)

    return correct / total if total else 0.0


def train():
    output_path = Path("models/steganalysis_cnn.pth")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    train_loader, validation_loader, test_loader = create_loaders(
        "data/train",
        "data/validation",
        "data/test"
    )

    model = SteganalysisCNN().to(DEVICE)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    epochs = 15

    for epoch in range(epochs):
        model.train()
        total_loss = 0.0

        for images, labels in train_loader:
            images = images.to(DEVICE)
            labels = labels.float().to(DEVICE)

            optimizer.zero_grad()
            outputs = model(images).squeeze(1)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        val_accuracy = evaluate(model, validation_loader)
        print(
            f"Epoch {epoch + 1}/{epochs} "
            f"Loss: {total_loss:.4f} "
            f"Validation Accuracy: {val_accuracy:.4f}"
        )

    test_accuracy = evaluate(model, test_loader)
    print(f"Test Accuracy: {test_accuracy:.4f}")

    torch.save(model.state_dict(), output_path)
    print(f"Model saved to {output_path}")


if __name__ == "__main__":
    train()
