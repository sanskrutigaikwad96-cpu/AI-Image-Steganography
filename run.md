# Running StegaAI Locally

This guide explains how to run the StegaAI project locally on your laptop using VS Code.

## 1. Setup Python environment

1. Open the repository folder in VS Code.
2. Open a terminal in VS Code (`Terminal > New Terminal`).
3. Create a virtual environment:

```bash
python3 -m venv .venv
```

4. Activate the virtual environment:

- macOS / Linux:

```bash
source .venv/bin/activate
```

- Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

- Windows CMD:

```cmd
.\.venv\Scripts\activate.bat
```

## 2. Install dependencies

Run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 3. Use VS Code task runner

The repository includes a VS Code task file at `.vscode/tasks.json`.

To run a task:

1. Open the command palette: `Ctrl+Shift+P` (Windows/Linux) or `Cmd+Shift+P` (macOS).
2. Type `Run Task` and press Enter.
3. Choose one of the available tasks:
   - `Install dependencies`
   - `Run Streamlit app`
   - `Generate dataset`
   - `Train CNN model`

## 4. Run the Streamlit web app locally

After installing dependencies, start the app using the task or command:

```bash
streamlit run app.py
```

Then open the browser to the local address shown in the terminal, usually:

```
http://localhost:8501
```

## 5. Generate the dataset

Place your source images in `data/raw/`.

Run:

```bash
python generate_dataset.py
```

This creates the following folders:

- `data/train/cover`
- `data/train/stego`
- `data/validation/cover`
- `data/validation/stego`
- `data/test/cover`
- `data/test/stego`

## 6. Train the steganalysis CNN

Use:

```bash
python ai/train.py
```

After training, the model is saved to:

- `models/steganalysis_cnn.pth`

## 7. Run from VS Code terminal

If you prefer the terminal instead of tasks, use these commands:

```bash
source .venv/bin/activate  # or Windows activation command
streamlit run app.py
```

## 8. Additional notes

- If you want to regenerate the dataset with different payload sizes, edit `generate_dataset.py` or pass new sizes using the script CLI.
- If the app reports `models/steganalysis_cnn.pth` missing, train the model first.
- Use `data/raw` for raw source images and keep the same raw images split into train/validation/test before generating stego images.
