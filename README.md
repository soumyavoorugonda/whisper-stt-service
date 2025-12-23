# whisper-stt-service

Lightweight Whisper-based speech-to-text service built with FastAPI.

## Run locally
docker build -t whisper-stt-service .
docker run -p 8000:8000 whisper-stt-service

## Example
curl -X POST http://localhost:8000/transcribe \
  -F "file=@sample.mp3"