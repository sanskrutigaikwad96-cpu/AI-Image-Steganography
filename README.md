# AI-Image-Steganography

StegaAI is a complete end-to-end Python project for secure image steganography and steganalysis.

## Features

- AES-256-GCM encrypted message hiding
- Deterministic adaptive LSB embedding
- Image quality metrics: MSE, PSNR, SSIM
- CNN-based steganalysis prediction
- Attack laboratory: JPEG compression, Gaussian noise, blur, resize
- Streamlit web UI for encoding, decoding, analysis, and attack simulation

## Project structure

- `app.py` - Streamlit application entrypoint
- `config/settings.py` - central configuration constants
- `core/crypto.py` - AES-256-GCM encryption and decryption
- `core/steganography.py` - deterministic payload embedding and extraction
- `core/image_analysis.py` - image quality analysis metrics
- `core/attacks.py` - attack simulation utilities
- `ai/model.py` - CNN architecture for steganalysis
- `ai/dataset.py` - dataset loader utilities for training
- `ai/train.py` - training script for the steganalysis model
- `ai/predict.py` - CNN prediction helper
- `utils/validators.py` - image validation helpers
- `generate_dataset.py` - create cover/stego datasets with train/validation/test splits
- `data_generator.py` - wrapper entrypoint for `generate_dataset.py`
- `evaluate.py` - evaluation script for trained model performance

## Dataset generation

The recommended dataset structure is:

```
data/
├── raw/
│   ├── img001.jpg
│   ├── img002.jpg
│   └── ...
├── train/
│   ├── cover/
│   └── stego/
├── validation/
│   ├── cover/
│   └── stego/
└── test/
    ├── cover/
    └── stego/
```

Generate a dataset from raw images with:

```bash
python generate_dataset.py
```

This creates:
- `data/train/cover`
- `data/train/stego`
- `data/validation/cover`
- `data/validation/stego`
- `data/test/cover`
- `data/test/stego`

The default pipeline uses multiple payload sizes and preserves the train/validation/test split before stego generation to avoid data leakage.

## Setup

1. Create and activate a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:

```bash
streamlit run app.py
```

## Usage

- `Dashboard` shows system capabilities and pipeline.
- `Encode` uploads an image, encrypts a message, hides it in the image, and analyzes quality.
- `Decode` extracts hidden data and decrypts it using the password.
- `AI Steganalysis` classifies uploaded images as cover or stego using a pretrained CNN.
- `Quality Analysis` computes MSE, PSNR, and SSIM between original and stego images.
- `Attack Laboratory` applies transformations and demonstrates how stego images change under attack.

## Notes

- The embedding order is deterministic and derived from the password, so the decoder can recover the payload.
- If `models/steganalysis_cnn.pth` is missing, the AI page will ask you to train the model first.
- Add raw source images under `data/raw` and generate the cover/stego dataset with `python generate_dataset.py`.
- Train the steganalysis model with `python ai/train.py` and evaluate with `python evaluate.py`.
