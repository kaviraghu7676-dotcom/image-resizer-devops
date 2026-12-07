FROM python:3.9-slim

WORKDIR /app

RUN pip install Pillow

COPY app.py .
COPY input.jpg .

CMD ["python", "app.py"]
