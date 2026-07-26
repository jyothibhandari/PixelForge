FROM python:3.14.6

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit","run","frontend/app.py","--server.address=0.0.0.0","--server.port=8501"]