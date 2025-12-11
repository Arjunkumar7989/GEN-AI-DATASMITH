# Architecture Diagram (Text)

Components:
1. **API (FastAPI)** - single `/process` endpoint. Orchestrates the flow.
2. **Extractor** - handles PDF, Image, Audio. Uses multi-step fallbacks:
   - PDF: pdfplumber -> OCR fallback
   - Image: pytesseract -> easyocr
   - Audio: whisper -> speech_recognition
3. **Planner** - intent detection + mandatory follow-up logic.
4. **Executor** - performs tasks. LLM-backed summarizer + rule-based fallback.
5. **UI** - static demo that calls `/process`. Shows extracted text, plan, follow-ups, and final result.

Flow:
User -> API -> Extractor -> Planner -> [Follow-up? -> wait] -> Executor -> Result

Deployment notes:
- Containerize (Dockerfile provided). Ensure Tesseract and ffmpeg installed.
- For evaluation without network, set `USE_LOCAL_LLM=true` and configure local model.