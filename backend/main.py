from io import BytesIO

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

from config.settings import MODEL_PATH
from core.crypto import encrypt_message, decrypt_message
from core.steganography import embed_data, extract_data
from core.image_analysis import analyze_image
from core.attacks import apply_attack
from ai.predict import load_model, predict, heuristic_predict
import requests
from pathlib import Path


app = FastAPI(title="StegaAI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


def image_stream_response(image: Image.Image, filename: str = "output.png") -> StreamingResponse:
    buf = BytesIO()
    image.save(buf, format="PNG")
    buf.seek(0)
    headers = {"Content-Disposition": f"attachment; filename=\"{filename}\""}
    return StreamingResponse(buf, media_type="image/png", headers=headers)


@app.post("/api/encode")
async def api_encode(
    file: UploadFile = File(...),
    message: str = Form(...),
    password: str = Form(...),
    output_name: str = Form("stego_output.png")
):
    try:
        content = await file.read()
        image = Image.open(BytesIO(content)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image upload")

    payload = encrypt_message(message, password)
    try:
        stego = embed_data(image, payload, password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return image_stream_response(stego, filename=output_name)


@app.post("/api/decode")
async def api_decode(file: UploadFile = File(...), password: str = Form(...)):
    try:
        content = await file.read()
        image = Image.open(BytesIO(content)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image upload")

    try:
        payload = extract_data(image, password)
        message = decrypt_message(payload, password)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return JSONResponse({"message": message})


@app.post("/api/analyze")
async def api_analyze(original: UploadFile = File(...), stego: UploadFile = File(...)):
    try:
        orig_bytes = await original.read()
        stego_bytes = await stego.read()
        orig = Image.open(BytesIO(orig_bytes)).convert("RGB")
        stg = Image.open(BytesIO(stego_bytes)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image upload")

    if orig.size != stg.size:
        raise HTTPException(status_code=400, detail="Images must have the same dimensions")

    metrics = analyze_image(orig, stg)
    return JSONResponse(metrics)


@app.post("/api/attack")
async def api_attack(file: UploadFile = File(...), attack: str = Form(...), intensity: int = Form(5)):
    try:
        content = await file.read()
        image = Image.open(BytesIO(content)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image upload")

    try:
        result = apply_attack(image, attack, intensity)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return image_stream_response(result, filename=f"attack_{attack}.png")


@app.on_event("startup")
def load_ai_model():
    app.state.model = None
    try:
        if MODEL_PATH.exists():
            app.state.model = load_model(MODEL_PATH)
    except Exception:
        app.state.model = None


@app.post("/api/predict")
async def api_predict(file: UploadFile = File(...)):
    try:
        content = await file.read()
        image = Image.open(BytesIO(content)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image upload")

    if getattr(app.state, "model", None) is not None:
        result = predict(image, app.state.model)
    else:
        result = heuristic_predict(image)

    return JSONResponse(result)


@app.get("/api/model/status")
async def model_status():
    path = Path(MODEL_PATH)
    return {
        "exists": path.exists(),
        "path": str(path),
        "size": path.stat().st_size if path.exists() else 0
    }


@app.post("/api/model/download")
async def model_download(url: str = Form(...)):
    """Download a pretrained model from a URL and save to MODEL_PATH."""
    try:
        resp = requests.get(url, stream=True, timeout=30)
        resp.raise_for_status()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Failed to fetch model: {exc}")

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    try:
        with open(MODEL_PATH, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to save model: {exc}")

    try:
        app.state.model = load_model(MODEL_PATH)
    except Exception:
        app.state.model = None

    return {"success": True, "exists": MODEL_PATH.exists()}
