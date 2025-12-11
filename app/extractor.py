import tempfile, os
from fastapi import UploadFile
from PIL import Image
import pdfplumber

async def extract_from_file(file: UploadFile):
    filename = file.filename or "upload"
    suffix = os.path.splitext(filename)[1].lower()
    data = await file.read()
    text = ""
    ocr_confidence = None
    # PDF path
    if suffix == '.pdf':
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(data); tmp.flush()
                with pdfplumber.open(tmp.name) as pdf:
                    pages = [p.extract_text() or "" for p in pdf.pages]
                    text = "\n".join(pages).strip()
        except Exception:
            text = ""
    # Image path with OCR fallback
    elif suffix in ['.png', '.jpg', '.jpeg', '.bmp']:
        try:
            import pytesseract
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(data); tmp.flush()
                img = Image.open(tmp.name)
                text = pytesseract.image_to_string(img)
        except Exception:
            try:
                import easyocr
                reader = easyocr.Reader(['en'], gpu=False)
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                    tmp.write(data); tmp.flush()
                    result = reader.readtext(tmp.name, detail=0)
                    text = "\n".join(result)
            except Exception:
                text = ""
    # Audio path with whisper fallback
    elif suffix in ['.mp3', '.wav', '.m4a', '.ogg']:
        try:
            import whisper
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(data); tmp.flush()
                model = whisper.load_model('small')
                res = model.transcribe(tmp.name)
                text = res.get('text','')
        except Exception:
            # best-effort fallback: return empty but not crash
            text = ""
    else:
        try:
            text = data.decode('utf-8')
        except Exception:
            text = ""
    return {"text": text, "ocr_confidence": ocr_confidence}