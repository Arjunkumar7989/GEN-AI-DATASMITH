from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
from .extractor import extract_from_file
from .planner import plan_intent
from .executor import execute_plan
from .utils import default_logger
import os

app = FastAPI(title="Agentic App - 80+ Ready")

@app.post("/process")
async def process(file: UploadFile = File(None), text: str = Form(None), user_action: str = Form(None)):
    logger = default_logger()
    input_text = text
    extracted = None
    if file is not None:
        logger.info(f"Received file: {file.filename}")
        extracted = await extract_from_file(file)
        input_text = extracted.get("text", "")
    if not input_text:
        return JSONResponse({"error":"No text or file content provided"}, status_code=400)

    plan = plan_intent(input_text, explicit_action=user_action)
    if plan.get("requires_followup"):
        return {"extracted_text": input_text, "plan": plan, "follow_up": plan.get("follow_up_question")}

    result = execute_plan(plan, input_text)
    return {"extracted_text": input_text, "plan": plan, "result": result}