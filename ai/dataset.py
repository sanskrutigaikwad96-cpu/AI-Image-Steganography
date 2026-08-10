from pathlib import Path

from torch.utils.data import DataLoader
from torchvision import datasets, transforms


def validate_dataset_dirs(train_dir, validation_dir, test_dir):
    required_dirs = [train_dir, validation_dir, test_dir]
    missing = [path for path in required_dirs if not Path(path).exists()]

    if missing:
        raise FileNotFoundError(
            "Generate the dataset first by running 'python generate_dataset.py'. "
            f"Missing dataset directories: {', '.join(missing)}"
        )


def create_loaders(train_dir, validation_dir, test_dir, batch_size=32):
    validate_dataset_dirs(train_dir, validation_dir, test_dir)

    transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    train_dataset = datasets.ImageFolder(train_dir, transform=transform)
    validation_dataset = datasets.ImageFolder(validation_dir, transform=transform)
    test_dataset = datasets.ImageFolder(test_dir, transform=transform)

    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    validation_loader = DataLoader(validation_dataset, batch_size=batch_size)
    test_loader = DataLoader(test_dataset, batch_size=batch_size)

    return train_loader, validation_loader, test_loader
