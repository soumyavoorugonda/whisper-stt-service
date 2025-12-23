FROM python:3.11-slim


RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

EXPOSE 8000

# CPU defaults
ENV WHISPER_DEVICE=cpum
ENV WHISPER_COMPUTE_TYPE=int8
ENV WHISPER_MODEL_SIZE=small

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
