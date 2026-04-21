FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir pandas sqlalchemy psycopg2-binary

CMD ["python", "main.py"]