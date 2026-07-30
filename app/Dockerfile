FROM python-3.12-slim
LABEL authors="roy"

WORKDIR /app

RUN apt-get update && apt-get install -y && apt-get install -y gcc libpq-dev python3-dev

ADD . .

RUN pip install --no-cache-dir -v -r requirements.txt

CMD ["fastapi", "dev", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]