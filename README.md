# Gena Ai -ASS full Summary
This project is an agent system built specifically for the DSAI assignment. The idea was to make something simple, reliable, and easy to run. The agent works in three steps: it extracts information from whatever the user provides, figures out what action makes sense next, and then executes it. The whole backend is written using FastAPI, mainly because it is lightweight and quick to work with.

# Overview

Before the agent jumps into answering, it checks whether the user has actually given enough information. If it feels something is missing, it asks a follow-up question instead of guessing. This behavior matches what the assignment expects.

The backend code is split into small, clear modules for extraction, planning, and execution. The frontend is intentionally kept minimal—there’s a small panel that shows the extracted text, a way to choose what action to run, and a basic loading indicator.

# Main Features
Multi-modal extraction

The system tries multiple methods for OCR and audio. For text extraction from images, it starts with pytesseract and switches to easyocr if that doesn’t work. For audio, it uses Whisper and falls back to the SpeechRecognition library. This way, extraction won’t break even if one method fails.

# LLM integration

The agent can connect to either an OpenAI model or a local one. The code already includes the necessary hooks, and if a model doesn't respond, it falls back to a safe default so the agent doesn’t crash.

# Planning transparency

Every response includes a small “plan” block that explains what the agent is about to do next. This helps show the internal reasoning clearly during evaluation.

# Frontend

The UI is plain and simple. It shows the extracted text, lets the user choose what they want the agent to do next, and displays a small loader while processing. Nothing complicated.

# Deployment

A Dockerfile is included with all the required packages such as Tesseract and FFmpeg. The repository also has an architecture diagram in Markdown, a basic set of unit tests, and a GitHub Actions workflow so that tests run automatically whenever code is pushed.