# StegaAI — Final Submission Report

## Project Title
StegaAI: An AI-Powered Secure Image Steganography and Steganalysis System Using Python

## 1. Project Overview
StegaAI is a complete end-to-end image security platform that combines cryptography, steganography, image quality analysis, and AI-based steganalysis in one application. The system allows users to hide encrypted messages inside cover images and later recover them using a password, while also analyzing whether an uploaded image contains hidden content.

The project was implemented as a professional, presentation-ready Python application with:
- AES-256-GCM encryption
- Deterministic adaptive LSB steganography
- Image fidelity metrics: MSE, PSNR, and SSIM
- CNN-based steganalysis workflow
- Attack simulation for robustness testing
- Streamlit-based dashboard and history tracking

## 2. Objectives Achieved
The implementation successfully covers the major objectives of the project:
1. Secure communication through encrypted steganographic embedding.
2. Recovery of hidden messages through password-based extraction.
3. Analysis of image quality before and after embedding.
4. AI-powered steganalysis for detecting suspicious stego images.
5. Attack laboratory for testing resilience against transformations.
6. Complete user interface suitable for demonstration and evaluation.

## 3. Core Functionalities
### 3.1 Secure Encoding
Users can upload an image, enter a confidential message, set a password, and hide the encrypted message inside the image.

### 3.2 Secure Decoding
Users can upload a stego image and recover the hidden message using the same password.

### 3.3 Image Quality Analysis
The system calculates:
- Mean Squared Error (MSE)
- Peak Signal-to-Noise Ratio (PSNR)
- Structural Similarity Index (SSIM)

### 3.4 AI Steganalysis
The project includes a CNN-based steganalysis pipeline that predicts whether an uploaded image is a cover image or a stego image.

### 3.5 Attack Laboratory
The platform simulates attacks such as:
- JPEG compression
- Resize
- Gaussian noise
- Gaussian blur
- Brightness adjustment

## 4. Technologies Used
- Python
- Streamlit
- Pillow
- OpenCV (optional fallback supported)
- NumPy
- scikit-image
- PyTorch
- FastAPI (backend API included)
- SQLite for history tracking
- Cryptography library for AES-GCM and PBKDF2

## 5. Project Structure
The final implementation is organized into the following major modules:
- app.py — Streamlit application entry point
- pages/encode_decode.py — encode/decode workflow UI
- pages/analysis_attack.py — AI analysis and attack lab UI
- pages/quality_analysis.py — image quality analysis UI
- pages/history.py — operation history and export UI
- core/crypto.py — encryption and decryption engine
- core/steganography.py — embedding and extraction logic
- core/image_analysis.py — MSE/PSNR/SSIM calculation
- core/attacks.py — attack simulation functions
- core/database.py — history storage
- ai/model.py — CNN architecture
- ai/predict.py — prediction logic
- generate_dataset.py — dataset generation for training

## 6. Implementation Highlights
- Password-based encryption ensures confidentiality.
- Deterministic embedding positions make recovery possible with the same password.
- The project is modular and easy to extend for academic or research purposes.
- The interface is user-friendly and suitable for live demonstrations.
- The solution follows a practical full-stack pattern for an AIML + cybersecurity project.

## 7. Testing and Verification
The implementation was verified using automated tests. The test suite was executed with:

```bash
python -m pytest -q
```

Result:
- 2 tests passed
- 0 failures

## 8. How to Run the Project
Please refer to the file [run.md](run.md) for complete step-by-step instructions.

### Quick Start
```bash
cd /workspaces/AI-Image-Steganography
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run app.py
```

Then open:
```text
http://localhost:8501
```

## 9. Future Scope
Possible future enhancements include:
- Better CNN training on a larger dataset
- Adaptive embedding using more advanced image region selection
- Real-time API integration for a web/mobile frontend
- Improved robustness against stronger attacks
- Cloud deployment and user authentication

## 10. Conclusion
StegaAI successfully demonstrates a complete AI-powered secure image steganography system with encryption, embedding, extraction, quality evaluation, steganalysis, and attack simulation. It is fully suitable for final-year project submission, viva demonstration, and academic evaluation.
