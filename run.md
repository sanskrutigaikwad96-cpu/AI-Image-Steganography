# Running StegaAI

This file contains the exact steps to run the final StegaAI project for demonstration, evaluation, or submission.

## 1. Open the project folder
```bash
cd /workspaces/AI-Image-Steganography
```

## 2. Create and activate a virtual environment
### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 3. Install dependencies
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. Run the Streamlit application
```bash
streamlit run app.py
```

Open the browser at:
```text
http://localhost:8501
```

## 5. Use the application
The app contains the following pages:
- Dashboard
- Encode / Decode
- AI Steganalysis
- Quality Analysis
- History

### Demo workflow
1. Upload a cover image.
2. Enter a message and password.
3. Encode the message into the image.
4. View the quality metrics.
5. Decode the image later with the same password.
6. Run AI analysis on uploaded images.
7. Test attacks in the Attack Lab.

## 6. Optional: generate a dataset
If you want to prepare the dataset for AI training:
```bash
python generate_dataset.py
```

This creates the dataset folders inside the data directory.

## 7. Optional: train the CNN model
If you want to train the steganalysis CNN:
```bash
python ai/train.py
```

The trained model is saved as:
```text
models/steganalysis_cnn.pth
```

## 8. Optional: run the backend API
If you want to use the FastAPI backend:
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

## 9. Verification
To verify the implementation after installation:
```bash
python -m pytest -q
```

Expected result:
- 2 tests passed
- 0 failures
