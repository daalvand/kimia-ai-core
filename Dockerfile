### 1st stage: Build dependencies
FROM python:3.12-slim AS builder

ENV http_proxy=http://host.docker.internal:10808
ENV https_proxy=http://host.docker.internal:10808

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    tesseract-ocr tesseract-ocr-eng libgl1-mesa-glx && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && pip install --no-cache-dir -r requirements.txt

### 2nd stage: Final runtime image
FROM python:3.12-slim

WORKDIR /app

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY . .

RUN mkdir -p storage/documents database/chroma_db

ENV PYTHONPATH=/app PYTHONUNBUFFERED=1

EXPOSE 7771

CMD ["gunicorn", "main:app", "-k", "uvicorn.workers.UvicornWorker", "-b", "0.0.0.0:7771", "--workers", "4", "--threads", "2"]
