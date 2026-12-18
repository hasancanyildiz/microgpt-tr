FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml .
COPY microgpt_tr/ ./microgpt_tr/

RUN python -m pip install --no-cache-dir -e . fastapi uvicorn

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "microgpt_tr.api:app", "--host", "0.0.0.0", "--port", "8000"]